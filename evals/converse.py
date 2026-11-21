"""Runs the 0.5.0 conversation and concept evaluations.

    python -m evals.converse --offline              who answers each turn, with a stand-in AI (free; also a test)
    python -m evals.converse --live --save FILE     the real AI: transcripts and token use, for reading by hand

The live run calls the real AI tutor for every AI turn and every concept question (about 50 answers, roughly
75,000 tokens), so it is run by hand, never by the tests, and paced to stay under the provider's per-minute limit.
Scores come from reading the saved transcripts against the rubric in evals/conversations.json and
evals/concepts.json; the automatic checks here (who answered, expected text, maths drawn, offer at the end, no
"Answer:" on idea answers, tables when asked) are only the parts a program can judge reliably.
"""
from __future__ import annotations

import argparse
from datetime import date
import json
import os
from pathlib import Path
import re
import sys
import time

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from physicsmind.answer import AI_TUTOR, _solve, make_answer  # noqa: E402
from physicsmind.conversation import history_for_ai, problem_in_play  # noqa: E402
from physicsmind.reader import HEIGHT, RANGE, T_FLIGHT, T_TOP  # noqa: E402
from evals.readability import measure  # noqa: E402

CONVERSATIONS = Path(__file__).with_name("conversations.json")
CONCEPTS = Path(__file__).with_name("concepts.json")
UNIT = {HEIGHT: "m", RANGE: "m", T_TOP: "s", T_FLIGHT: "s"}
PACE_SECONDS = 15   # between real AI calls: about 1,500 tokens each against 8,000 tokens a minute


def stand_in_tutor(question, history=()):
    """Offline: a fixed reply; practice requests get a practice question the solver can check."""
    if "time of flight" in question:
        return ("**Practice question:** A ball is kicked at 20 m/s at 30° above the horizontal and lands on level "
                "ground. Find its time of flight. Take g = 9.8 m/s².\n\nWant a hint?", "stand-in", None)
    if "maximum height" in question:
        return ("**Practice question:** A ball is thrown straight up at 15 m/s. How high does it go? "
                "Take g = 9.8 m/s².\n\nWant a hint?", "stand-in", None)
    if "question" in question.lower():
        return ("**Practice question:** A bike speeds up from 2 m/s to 12 m/s in 5 s. What is its acceleration?"
                "\n\nWant a hint?", "stand-in", None)
    return "A stand-in explanation.", "stand-in", None


def _attempt_text(kind: str, messages: list[dict]) -> str | None:
    """The student's answer, right or wrong, worked out from the checked result of the problem in play."""
    solved = _solve(problem_in_play(messages))
    if not solved:
        return None
    reading, solution = solved
    ask = (reading.asks or [HEIGHT])[0]
    value = {HEIGHT: solution.rise, RANGE: solution.range, T_TOP: solution.time_to_top,
             T_FLIGHT: solution.time_of_flight}[ask]
    if kind == "wrong":
        value *= 1.5
    return f"I got {value:.2f} {UNIT[ask]}"


def run_conversation(conv: dict, tutor, pace: float = 0.0) -> list[dict]:
    messages, turns = [], []
    for turn in conv["turns"]:
        say = turn.get("say") or _attempt_text(turn["attempt"], messages)
        if say is None:
            turns.append({"turn": turn, "say": f"(attempt: {turn['attempt']})", "route": "no checkable problem",
                          "text": "", "history": None, "checks": ["the practice question is not one the solver can check"]})
            continue
        history_sent = len(history_for_ai(say, messages))
        answer = make_answer(say, tutor=tutor, history=list(messages))
        if answer.used_ai and pace:
            time.sleep(pace)
        messages += [{"role": "user", "content": say},
                     {"role": "assistant", "content": answer.text, "response_type": answer.response_type,
                      "problem": answer.problem, "summary": answer.summary, "ask": answer.ask}]
        turns.append({"turn": turn, "say": say, "route": answer.response_type, "text": answer.text,
                      "history": history_sent if answer.used_ai else None, "checks": _checks(turn, answer),
                      "verification": answer.verification})
    return turns


def _checks(turn: dict, answer) -> list[str]:
    """Problems a program can see. An empty list means none were found (not that the reply is good)."""
    problems = []
    if answer.response_type != turn["route"]:
        problems.append(f"answered by {answer.response_type}, expected {turn['route']}")
    for text in turn.get("expect", []):
        if text.lower() not in answer.text.lower():
            problems.append(f"missing “{text}”")
    if answer.response_type == AI_TUTOR:
        # The lines PhysicsMind adds under a reply (a checked result, a wrong sum) are not the AI's; the offer comes
        # before them.
        m = measure(re.split(r"\n\n\*(?:✅ PhysicsMind's checked result|🔢 PhysicsMind's code found)", answer.text)[0])
        if not m["blocks_ok"]:
            problems.append("maths blocks broken")
        if not m["offer"]:
            problems.append("no offer at the end")
        if turn.get("table") and not m["tables"]:
            problems.append("asked for a table, none given")
        for phrase in turn.get("avoid", []):
            if phrase.lower() in answer.text.lower():
                problems.append(f"says “{phrase}”")
    return problems


def _history_check(turn: dict, sent) -> list[str]:
    if sent is None or "history" not in turn:
        return []
    if turn["history"] == "none" and sent:
        return [f"sent {sent} earlier messages on a new topic"]
    if turn["history"] == "some" and not sent:
        return ["sent no earlier messages on a follow-up"]
    return []


def report(conv_results, concept_results, title: str, usage_line: str) -> str:
    lines = [f"# {title}", "", f"Run {date.today().isoformat()}. {usage_line}", ""]
    turns = [t for _, ts in conv_results for t in ts]
    routed = sum(1 for t in turns if t["route"] == t["turn"]["route"])
    flagged = sum(1 for t in turns if t["checks"] or _history_check(t["turn"], t["history"]))
    lines += [f"**Conversations:** {len(conv_results)} conversations, {len(turns)} turns; right part answered "
              f"{routed} of {len(turns)}; turns with an automatic flag: {flagged}.", ""]
    ai = [t.get("verification", "") for t in turns] + [a.verification for _, a in concept_results]
    ai = [v for v in ai if v.startswith("LLM")]
    lines += [f"**Explanation notes:** {len(ai)} AI answers; guided by notes {sum('guided by' in v for v in ai)}, "
              f"not covered {sum('not covered' in v for v in ai)}; rewritten after a known wrong claim "
              f"{sum('rewritten' in v for v in ai)}; correction line shown "
              f"{sum(1 for t in turns if '⚠️ PhysicsMind' in t['text']) + sum(1 for _, a in concept_results if '⚠️ PhysicsMind' in a.text)}.", ""]
    for conv, ts in conv_results:
        lines += [f"## {conv['id']}: {conv['what']}", ""]
        for t in ts:
            flags = t["checks"] + _history_check(t["turn"], t["history"])
            hist = "" if t["history"] is None else f", AI shown {t['history']} earlier messages; {t['verification']}"
            lines += [f"**Student:** {t['say']}", "",
                      f"*Answered by: {t['route']}{hist}.{' Flags: ' + '; '.join(flags) if flags else ''}*", ""]
            if t["turn"].get("rubric"):
                lines += [f"*Rubric: {t['turn']['rubric']}*", ""]
            lines += ["> " + t["text"].replace("\n", "\n> "), "", "Judgement: _to be read_", ""]
    if concept_results:
        lines += ["## Concept questions", ""]
        for item, answer in concept_results:
            m = measure(answer.text)
            flags = [f"says “{p}”" for p in item["avoid"] if p.lower() in answer.text.lower()]
            if re.search(r"\*\*Answer:", answer.text):
                flags.append("“Answer:” line on an idea answer")
            if not m["blocks_ok"]:
                flags.append("maths blocks broken")
            lines += [f"### {item['id']} ({item['topic']}, {item['level']}): {item['q']}", "",
                      f"*{answer.verification}. {m['words']} words, {m['formulas']} formulas. "
                      f"Key points: {'; '.join(item['key'])}."
                      f"{' Flags: ' + '; '.join(flags) if flags else ''}*", "",
                      "> " + answer.text.replace("\n", "\n> "), "", "Judgement: _to be read_", ""]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--offline", action="store_true")
    mode.add_argument("--live", action="store_true")
    parser.add_argument("--save", type=Path)
    parser.add_argument("--only", help="comma-separated ids (C01,K05) to run just those")
    parser.add_argument("--title", default="PhysicsMind 0.5 conversation and concept evaluation")
    parser.add_argument("--groq-only", action="store_true", help="don't fall back to OpenRouter")
    args = parser.parse_args(argv)
    conversations = json.loads(CONVERSATIONS.read_text(encoding="utf-8"))["conversations"]
    concepts = json.loads(CONCEPTS.read_text(encoding="utf-8"))["questions"]
    if args.only:
        wanted = set(args.only.split(","))
        conversations = [c for c in conversations if c["id"] in wanted]
        concepts = [c for c in concepts if c["id"] in wanted]
    sys.stdout.reconfigure(encoding="utf-8")
    if args.offline:
        results = [(c, run_conversation(c, stand_in_tutor)) for c in conversations]
        bad = [(c["id"], t["say"], t["route"], t["turn"]["route"]) for c, ts in results for t in ts
               if t["route"] != t["turn"]["route"] or _history_check(t["turn"], t["history"])]
        print(f"{sum(len(ts) for _, ts in results)} turns; wrong part or history: {len(bad)}")
        for item in bad:
            print("  ", item)
        return 1 if bad else 0
    from physicsmind.config import use_only_own_keys
    from dotenv import load_dotenv
    use_only_own_keys()
    load_dotenv(override=True)
    if args.groq_only:
        # A run answered partly by the backup model can't be compared with earlier runs; with this, a Groq refusal
        # shows as "AI unavailable" in the transcript instead.
        os.environ["OPENROUTER_API_KEY"] = ""
    from physicsmind import usage
    conv_results, concept_results = [], []

    def save() -> str:
        # Written after every item, so a run stopped part-way (for example by the provider's daily token limit,
        # which stopped a run on 19 Nov 2026) keeps everything answered so far.
        text = report(conv_results, concept_results, args.title,
                      f"Token use (as counted by the provider): {usage.TODAY.report()}.")
        if args.save:
            args.save.write_text(text, encoding="utf-8")
        return text

    for c in conversations:
        conv_results.append((c, run_conversation(c, _live_tutor(), pace=PACE_SECONDS)))
        save()
        print(f"{c['id']} done; {usage.TODAY.report()}", flush=True)
    for item in concepts:
        concept_results.append((item, make_answer(item["q"], tutor=_live_tutor())))
        save()
        time.sleep(PACE_SECONDS)
        print(f"{item['id']} done; {usage.TODAY.report()}", flush=True)
    print(save()[:3000])
    return 0


def _live_tutor():
    from physicsmind.tutor import ask_tutor
    return lambda question, history=(): ask_tutor(question, history)


if __name__ == "__main__":
    raise SystemExit(main())
