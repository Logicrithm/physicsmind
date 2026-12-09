"""PhysicsMind's explanation notes: school-level facts and checked examples the AI tutor is given, and the known
wrong claims its answers are checked for. Design: docs/explanation-library.md. The notes are in data/notes.json.

    python -m physicsmind.notes --sheet docs/explanation-notes-review.md   writes the review sheet for a teacher
    python -m physicsmind.notes --scan FILE...                              lists every sentence the checks flag

The notes are drafts until a teacher reviews them, and the labels in the app say so. Checking an answer for known
wrong claims is not the same as checking it: it catches the misconceptions written down here, in the wordings the
patterns cover, and nothing else.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import json
from pathlib import Path
import re

NOTES_FILE = Path(__file__).with_name("data") / "notes.json"
MAX_NOTES = 2   # at most this many notes go to the AI with one question (each costs about 280-580 tokens)


@dataclass(frozen=True)
class Claim:
    note_id: str
    says: str            # the wrong claim in plain words
    correction: str      # shown to the student, after "That's not right: "
    all_of: tuple[re.Pattern, ...]
    none_of: tuple[re.Pattern, ...]
    context: tuple[re.Pattern, ...] = ()   # must appear somewhere in the whole answer ("If its speed were slower,
                                           # it would spiral inward" names the Moon only in an earlier sentence)

    def matches(self, sentence: str, answer: str = "") -> bool:
        return (all(p.search(sentence) for p in self.all_of) and not any(p.search(sentence) for p in self.none_of)
                and all(p.search(answer or sentence) for p in self.context))


@dataclass(frozen=True)
class Note:
    id: str
    title: str
    triggers: tuple[re.Pattern, ...]
    facts: tuple[str, ...]
    examples: tuple[str, ...]
    avoid: tuple[str, ...]
    claims: tuple[Claim, ...]
    sources: tuple[str, ...]
    reviewed: bool
    reviewed_by: str = ""

    def score(self, text: str) -> int:
        return sum(1 for p in self.triggers if p.search(text))


@dataclass(frozen=True)
class Finding:
    """A sentence in an AI answer that matches a known wrong claim, or presents the answer as checked."""
    sentence: str
    says: str
    correction: str

    def line(self) -> str:
        quoted = self.sentence if len(self.sentence) <= 160 else self.sentence[:157].rstrip() + "…"
        return f"the reply above says “{quoted}” That's not right: {self.correction}"


def _compile(patterns) -> tuple[re.Pattern, ...]:
    return tuple(re.compile(p, re.I) for p in patterns)


@lru_cache(maxsize=1)
def all_notes() -> tuple[Note, ...]:
    data = json.loads(NOTES_FILE.read_text(encoding="utf-8"))
    notes = []
    for n in data["notes"]:
        claims = tuple(Claim(n["id"], c["says"], c["correction"], _compile(c["all"]), _compile(c["none"]),
                             _compile(c.get("context", ()))) for c in n["wrong_claims"])
        review = n.get("review", {})
        notes.append(Note(n["id"], n["title"], _compile(n["triggers"]), tuple(n["facts"]), tuple(n["examples"]),
                          tuple(n["avoid"]), claims, tuple(n["sources"]), review.get("status") == "reviewed",
                          review.get("by", "")))
    return tuple(notes)


def choose(question: str, history: list[dict] | tuple = ()) -> list[Note]:
    """The notes relevant to this question: words in the question count twice, words in the earlier student
    messages the AI will see (a follow-up such as "explain that more simply") once. At most MAX_NOTES."""
    earlier = " ".join(m.get("content", "") for m in history if m.get("role") == "user")
    scored = [(2 * n.score(question) + n.score(earlier), i, n) for i, n in enumerate(all_notes())]
    scored = [s for s in scored if s[0] > 0]
    scored.sort(key=lambda s: (-s[0], s[1]))
    return [n for _, _, n in scored[:MAX_NOTES]]


def instructions(notes: list[Note], corrections: list[Finding] = ()) -> str:
    """The extra system message the AI gets with the question. "" when there are no notes and nothing to correct."""
    if not notes and not corrections:
        return ""
    parts = []
    if notes:
        parts.append("PhysicsMind's notes for this question. Keep every claim in your answer consistent with them. "
                     "For an everyday example, use one listed here or none. If part of the question goes beyond "
                     "these notes, answer that part carefully and say in one short sentence that it goes beyond "
                     "PhysicsMind's notes. Otherwise never mention the notes or their lists to the student (not "
                     "\"from the allowed list\").")
        for note in notes:
            parts.append(f"\nNOTE: {note.title}\nFacts:\n" + "\n".join(f"- {f}" for f in note.facts))
            if note.examples:
                parts.append("Examples you may use:\n" + "\n".join(f"- {e}" for e in note.examples))
            if note.avoid:
                parts.append("Never say or use:\n" + "\n".join(f"- {a}" for a in note.avoid))
    if corrections:
        parts.append("\nA first draft of this answer contained these mistakes. Write the whole answer again without "
                     "them, and don't mention the draft:\n"
                     + "\n".join(f"- It said: “{c.sentence}” Wrong, because {c.correction}" for c in corrections))
    return "\n".join(parts)


# Sentences that would make an AI answer look checked. Only PhysicsMind's code adds checked-result lines, and the
# AI is told never to claim its answer was checked; these catch it doing so anyway.
FORGED_LINE = re.compile(r"^\s*(?:[*_>]\s*)*(?:✅|🔢|⚠️|\[Checked by)", re.M)
CLAIMS_CHECKED = re.compile(
    r"\b(?:checked|verified|confirmed|validated|double-checked)\s+by\s+(?:PhysicsMind|the solver|PhysicsMind's|the code|"
    r"code|a solver|SymPy|the app)|\bPhysicsMind(?:'s)?\s+(?:solver|code)\s+(?:has\s+)?(?:checked|verified|confirmed)",
    re.I)
CHECKED_CORRECTION = ("this AI answer was not checked by PhysicsMind's code or solver; only results labelled "
                      "“checked” under a solver answer are.")


def sentences(text: str) -> list[str]:
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)   # formulas are not sentences
    parts = re.split(r"(?<=[.!?])\s+|\n+", text)
    return [p.strip(" *_>-") for p in parts if len(p.strip(" *_>-")) > 3]


def check(text: str) -> list[Finding]:
    """Every sentence of an AI answer that says a known wrong thing (from any note) or claims to be checked."""
    found, seen = [], set()
    for sentence in sentences(text):
        for note in all_notes():
            for claim in note.claims:
                if claim.matches(sentence, text) and (sentence, claim.says) not in seen:
                    seen.add((sentence, claim.says))
                    found.append(Finding(sentence, claim.says, claim.correction))
        if CLAIMS_CHECKED.search(sentence) and not re.search(r"\bnot\b|n't\b|never", sentence, re.I):
            found.append(Finding(sentence, "the AI answer claims to be checked", CHECKED_CORRECTION))
    return found


def remove_forged_lines(text: str) -> str:
    """Lines the AI wrote that look like PhysicsMind's own checked-result or correction lines are removed."""
    return "\n".join(line for line in text.split("\n") if not FORGED_LINE.match(line)).strip()


def correction_note(findings: list[Finding]) -> str:
    """The line shown under an AI answer that still says a known wrong thing after the second try. A claim to be
    checked by PhysicsMind is found by code, not by the notes, so its line does not mention the notes (the notes are
    off for students, owner 4 Dec 2026)."""
    lines = [f"⚠️ PhysicsMind: {f.line()}" if f.correction == CHECKED_CORRECTION
             else f"⚠️ PhysicsMind's notes: {f.line()}" for f in findings]
    return "*" + "*\n\n*".join(lines) + "*"


def label(notes: list[Note]) -> str:
    """Added to the caption under an AI answer, so a student can see what guided it."""
    if not notes:
        return "not covered by PhysicsMind's notes"
    kind = "teacher-reviewed" if all(n.reviewed for n in notes) else "draft"
    return f"guided by PhysicsMind's {kind} notes on " + " and ".join(n.title for n in notes)


def review_sheet() -> str:
    """A sheet a teacher can read and tick, generated from the notes (docs/explanation-notes-review.md)."""
    lines = ["# PhysicsMind explanation notes: review sheet", "",
             "Generated from `physicsmind/data/notes.json` by `python -m physicsmind.notes --sheet`; don't edit by hand.",
             "", "For each line, tick it if it is correct and suitable for school students, or write the change.",
             "A note is marked reviewed only when every line of it is ticked. No names are needed: write your role "
             "(for example \"class 11 physics teacher\") and the date.", ""]
    for note in all_notes():
        status = f"reviewed by {note.reviewed_by}" if note.reviewed else "DRAFT, not yet reviewed"
        lines += [f"## {note.title} (`{note.id}`): {status}", "", "Sources: " + "; ".join(note.sources), "",
                  "**Facts**", ""] + [f"- [ ] {f}" for f in note.facts]
        lines += ["", "**Examples the AI may use**", ""] + [f"- [ ] {e}" for e in note.examples]
        lines += ["", "**Never say or use**", ""] + [f"- [ ] {a}" for a in note.avoid]
        lines += ["", "**Corrections shown to students when an answer says a known wrong thing**", ""]
        lines += [f"- [ ] If it says {c.says}: “{c.correction}”" for c in note.claims]
        lines += ["", "Reviewed by (role): ________  Date: ________", ""]
    return "\n".join(lines)


def quoted_answers(transcript: str) -> list[str]:
    """The replies in a saved evaluation transcript: each run of lines starting with ">" is one reply."""
    answers, current = [], []
    for line in transcript.split("\n"):
        if line.startswith(">"):
            current.append(line[1:].lstrip())
        elif current:
            answers.append("\n".join(current))
            current = []
    if current:
        answers.append("\n".join(current))
    return answers


def main(argv=None) -> int:
    import argparse
    import sys
    parser = argparse.ArgumentParser(description="PhysicsMind explanation notes")
    parser.add_argument("--sheet", type=Path, help="write the review sheet here")
    parser.add_argument("--scan", nargs="+", type=Path, help="files to scan for flagged sentences")
    args = parser.parse_args(argv)
    sys.stdout.reconfigure(encoding="utf-8")
    if args.sheet:
        args.sheet.write_text(review_sheet(), encoding="utf-8")
        print(f"wrote {args.sheet}")
    for path in args.scan or []:
        for answer in quoted_answers(path.read_text(encoding="utf-8")):
            for finding in check(answer):
                print(f"{path.name}: [{finding.says}] {finding.sentence[:300]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
