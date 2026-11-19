"""What a message means in the conversation so far (0.5.0, 19 Nov 2026).

Plain functions with no Streamlit and no AI, so they are tested like the question reader. The question reader and
the solver never see the conversation: these functions only decide which complete problem text to give them, or what
the AI tutor is shown.

A conversation is the app's list of messages: {"role": "user" | "assistant", "content": ...}. Assistant messages
may also carry what this module needs:
- "response_type": who answered (solver, clarification, ai_tutor, attempt_check, hint, ...);
- "problem": the complete problem text the reply was about ("" when there was none);
- "summary": a short labelled line of checked results, shown to the AI instead of the solver's full working.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import re

from .reader import (HEIGHT, RANGE, SOLVABLE, T_FLIGHT, T_TOP, UNCLEAR, Reading, _asked, _show, normalise,
                     quantities, read_question)

CLARIFICATION, SOLVER, AI_TUTOR = "clarification", "solver", "ai_tutor"
ATTEMPT_CHECK, HINT = "attempt_check", "hint"

EXCHANGES_FOR_AI = 3        # the AI sees at most the last 3 questions and replies
USER_CHARS = 500            # each earlier student message is cut to this
REPLY_CHARS = 700           # each earlier AI reply is cut to this
HISTORY_CHARS = 4800        # about 1,200 tokens of history at most; the oldest messages go first

# --- Recognising what a message is ---

QUESTION_START = re.compile(r"^\s*(?:what|why|how|when|where|which|who|explain|define|describe|derive|prove|show|"
                            r"tell|give|can|could|would|should|is|are|does|do|did|will|please|compare|list|state)\b",
                            re.I)
# A message that leans on what came before. Without one of these, a complete question starts a new topic and the AI
# is not shown the earlier conversation (so an old topic can't leak into a new one).
REFERS_BACK = re.compile(
    r"\b(?:that|this|these|those|it|its|it's|they|them|their|the same|above|previous|earlier|last one|again|more|"
    r"simpler|simply|easier|another|instead|example|understand|understood|confus\w*|lost|still|"
    r"don'?t get|didn'?t get|not clear|unclear|hint|clue|solution|answer|step|steps|next|continue|go on|"
    r"what about|and if|what if|also|but|there|then|in that case|squared?|half|table|"
    r"stands? for|(?:do|did) you mean|you said|like i'?m|eli5|"
    r"the (?:formula|equation|bottom|top|first|second|last|graph|example|unit|units|symbol|symbols|letter|"
    r"derivation|proof|reason|number|value|result|half|square|power|\d+))\b"
    r"(?!\s+(?:for|of)\s+(?!it\b|that\b|this\b))", re.I)   # "the formula for electrical power" names a new subject
# Words too common to show that two questions share a subject (see same_subject).
COMMON_WORDS = {"what", "when", "where", "which", "does", "with", "from", "that", "this", "about", "there", "have",
                "explain", "please", "give", "question", "mean", "means", "like", "would", "could", "should",
                "your", "into", "make", "more", "some", "many", "much", "also", "then", "than", "them", "they",
                "between", "difference", "show", "tell", "know", "want", "work", "works", "happen", "happens",
                "example", "simple", "simply", "physics", "thing", "things", "really", "just", "it's", "isn't",
                "doesn't", "different", "same", "other", "something", "anything", "kind", "type", "used", "using",
                "find", "calculate", "value", "answer", "define", "describe", "meaning", "it", "is", "are"}
ATTEMPT_WORDS = re.compile(
    r"\b(?:i think|i got|i get|i'm getting|im getting|i found|i calculated|i worked out|my answer|is it|"
    r"is the answer|answer is|it is|it's|its|comes to|equals|i have)\b|=", re.I)
BARE_ANSWER = re.compile(r"^\s*(?:about|approx\.?|approximately|~)?\s*-?\d[\d.,]*\s*(?:x\s*10\^?-?\d+\s*)?"
                         r"[a-z/^0-9²³°\s.]{0,12}\??\s*$", re.I)
WANTS_SOLUTION = re.compile(
    r"\b(?:show|give|tell|see)\b[^.?!]{0,25}\b(?:solution|answer|working|steps|how to (?:do|solve) it)\b|"
    r"^\s*(?:the\s+)?(?:solution|answer|worked solution)\s*\??\s*$|\bi give up\b|\bworked solution\b", re.I)
WANTS_HINT = re.compile(r"\b(?:hint|clue|help me start|where (?:do|should) i start|how (?:do|should) i start|"
                        r"another hint|more help)\b", re.I)
PRACTICE_MARK = re.compile(r"\*\*Practice question:?\*\*:?\s*(.+?)(?=\n\s*\n|\Z)", re.S | re.I)


def last_reply(history: list[dict]) -> dict | None:
    return next((m for m in reversed(history) if m.get("role") == "assistant"), None)


def is_new_question(message: str) -> bool:
    """A message that asks something of its own (a question mark, a question word, or something the reader counts as
    an ask). Such a message is never merged into an earlier problem."""
    text = normalise(message)
    asks, others, _ = _asked(text)
    return bool("?" in message or QUESTION_START.match(message) or asks or others)


FILLER = {"what", "why", "how", "is", "are", "the", "a", "so", "really", "please", "ok", "okay", "huh", "go", "on",
           "and", "then", "but", "wait", "hmm", "sorry", "yes", "no", "right", "sure", "i", "see", "now", "more"}


def refers_back(message: str) -> bool:
    """Leans on what came before: a back-reference word, or nothing but filler ("Why?", "Go on", "Really?").
    "What is momentum?" names its own subject, so it doesn't."""
    words = [w.lower() for w in re.findall(r"[A-Za-z']+", message)]
    return bool(REFERS_BACK.search(message)) or not [w for w in words if w not in FILLER]


def _subject_words(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z']{4,}", (text or "").lower()) if w not in COMMON_WORDS}


def same_subject(message: str, history: list[dict]) -> bool:
    """The message shares a subject word with the student's last question or the problem being discussed:
    "What would the energy be for a 2 kg ball?" after "What is kinetic energy?" (a probe of 57 follow-ups on
    19 Nov 2026 found 20 that lost the conversation because they had no back-reference word)."""
    last_question = next((m.get("content", "") for m in reversed(history) if m.get("role") == "user"), "")
    return bool(_subject_words(message) & _subject_words(last_question + " " + problem_in_play(history)))


# Asking for a question to practise on. Read before the question reader, which would otherwise take "give me a
# question on maximum height" as a height problem with the numbers missing (found by the 0.5 tests).
WANTS_PRACTICE = re.compile(r"\b(?:give|set|make|ask|send|try)\b(?: me| us)?\b.{0,25}\b(?:question|problem|exercise|"
                            r"example to (?:try|solve)|one to (?:try|solve))s?\b|\bpractice (?:question|problem)s?\b|"
                            r"\b(?:quiz|test) me\b|\banother (?:one|question|problem)\b", re.I)


# One-word answers to "which way is it thrown?", written the way the reader's direction patterns expect.
SHORT_DIRECTIONS = {"up": "It is thrown straight up.", "upward": "It is thrown straight up.",
                    "upwards": "It is thrown straight up.", "down": "It is thrown downward.",
                    "downward": "It is thrown downward.", "downwards": "It is thrown downward.",
                    "sideways": "It is thrown horizontally.", "horizontal": "It is thrown horizontally.",
                    "horizontally": "It is thrown horizontally."}


def merged_clarification(message: str, history: list[dict]) -> tuple[str, Reading] | None:
    """When PhysicsMind's last reply asked to clear something up and this message only supplies the missing piece
    ("straight up", "30°", "from a 20 m cliff"), the original problem plus the reply, read again. None when the
    message is something else: a new question, or a reply that changes nothing the reader can use ("thanks")."""
    last = last_reply(history)
    if not last or last.get("response_type") != CLARIFICATION or not last.get("problem"):
        return None
    if is_new_question(message) or len(message.split()) > 25:
        return None
    original = last["problem"]
    reply = SHORT_DIRECTIONS.get(re.sub(r"[^a-z ]", "", message.lower()).strip(), message.strip())
    combined = f"{original.rstrip()} {reply}"
    before, after = read_question(original), read_question(combined)
    # Joined when the reply helped: now solvable, or still unclear but about something else, or it supplies a detail
    # the reader uses ("upwards" while the speed is still missing). "thanks" supplies nothing, so it isn't joined.
    if after.status == SOLVABLE or (after.status == UNCLEAR and (after.reasons != before.reasons
                                                                  or supplies_detail(message))):
        return combined, after
    return None


DETAIL_WORDS = re.compile(r"\b(?:up|upwards?|down|downwards?|vertical(?:ly)?|horizontal(?:ly)?|straight|angle|degrees?|"
                          r"from|off|cliff|building|tower|height|high|tall|ground|level|air resistance|gravity|g)\b", re.I)


def supplies_detail(message: str) -> bool:
    """A number with a unit, or a word about direction, angle, height or gravity."""
    found, _ = quantities(normalise(message))
    return any(q.kind for q in found) or bool(DETAIL_WORDS.search(message))


def problem_in_play(history: list[dict]) -> str:
    """The problem the conversation is about now: the one recorded with PhysicsMind's last reply. Every reply records
    one ("" when the student moved to a new topic), so an older problem can't be picked up by mistake: after a
    projectile problem and then an unrelated question, "I got 40 m" is not checked against the projectile."""
    last = last_reply(history)
    return (last or {}).get("problem", "")


def practice_question(text: str) -> str:
    """The practice question an AI reply gives, marked "**Practice question:**" as its instructions ask.

    The question can run over several paragraphs ("...above the horizontal. Take g = 9.8 m/s²." then, after a
    blank line, "Calculate the total time..."; final live run, 19 Nov 2026): every paragraph up to the closing offer
    ("Want a worked example...?") or a hint/answer heading belongs to it, three at most."""
    match = PRACTICE_MARK.search(text or "")
    if not match:
        return ""
    paragraphs = re.split(r"\n\s*\n", text[match.start(1):])
    kept = []
    for paragraph in paragraphs[:3]:
        if kept and AFTER_QUESTION.match(paragraph):
            break
        kept.append(paragraph)
    return plain_maths(re.sub(r"\s+", " ", " ".join(kept)).strip())


# Where a practice question ends: the AI's closing offer, or a heading such as "**Hint:**" or "**Answer:**".
AFTER_QUESTION = re.compile(r"\s*[*_]*\s*(?:want|would you|do you|shall i|let me know|need a|try it|good luck|"
                            r"hint|answer|solution|tip|note)\b", re.I)


def plain_maths(text: str) -> str:
    r"""The AI writes its practice questions with LaTeX ("$15\ \text{m/s}$", "$35^\circ$") even when asked not to,
    and the question reader cannot read that, so answers to them went unchecked (C07 and C08 in the live 0.5
    evaluation, 19 Nov 2026). This turns simple maths back into plain text: "15 m/s", "35°", "g = 9.8 m/s²"."""
    text = re.sub(r"\^\s*\{?\s*\\circ\s*\}?", "°", text)
    text = re.sub(r"\\(?:text|mathrm|mathit|operatorname)\s*\{([^{}]*)\}", r"\1", text)
    text = re.sub(r"\^\s*\{?\s*2\s*\}?", "²", text)
    text = re.sub(r"\^\s*\{?\s*3\s*\}?", "³", text)
    text = re.sub(r"\\[ ,;:!]|~", " ", text)
    text = re.sub(r"\\(?:times|cdot)", "×", text)
    text = re.sub(r"\\(?:approx)", "≈", text)
    text = re.sub(r"\\theta", "θ", text)
    text = re.sub(r"\\[()\[\]]", "", text)          # \( g = 9.8 \) and \[ ... \] (Groq, 19 Nov 2026)
    text = text.replace("$", "")
    return re.sub(r"[ \t]+", " ", text).strip()


@dataclass
class Attempt:
    value: float      # in SI units
    kind: str         # length, time, speed, ...
    written: str      # as the student wrote it, e.g. "20.4 m"
    digits: int       # decimal places the student gave, for "right to the precision you gave"
    factor: float = 1.0   # from SI to the student's unit (1/1000 for km, 1/60 for minutes)


def student_attempt(message: str) -> Attempt | None:
    """A message that gives a number as an answer ("I think it's 5 m/s²", "I got 20.4 m", "2.04 s?") and no new
    problem. Only the first quantity with a unit counts."""
    if len(message) > 200 or read_question(message).status == SOLVABLE:
        return None
    if not (ATTEMPT_WORDS.search(message) or BARE_ANSWER.match(message)):
        return None
    found, _ = quantities(normalise(message))
    with_unit = [q for q in found if q.kind and q.kind != "angle"]
    if not with_unit or len(with_unit) > 2:
        return None
    q = with_unit[0]
    written_number = re.match(r"-?[\d,]*\.?(\d*)", q.written.replace(",", ""))
    digits = len(written_number.group(1)) if written_number else 0
    factor = q.number / q.value if q.value else 1.0
    return Attempt(q.value, q.kind, q.written, digits, factor)


KIND_OF = {HEIGHT: "length", RANGE: "length", T_TOP: "time", T_FLIGHT: "time"}


def matches(attempt: Attempt, checked: float) -> bool:
    """Right if it agrees within 1%, or to the precision the student wrote (20 m for 20.41 m is right to the metre),
    compared in the student's own unit."""
    shown = checked * attempt.factor
    given = attempt.value * attempt.factor
    tolerance = max(0.01 * abs(shown), 0.5 * 10 ** (-attempt.digits))
    return math.isclose(given, shown, abs_tol=tolerance)


def feedback_question(message: str, history: list[dict]) -> str:
    """The `question` saved with feedback: a follow-up such as "explain that more simply" means nothing on its own,
    so the student's previous message is added. Fits the existing 4,000-character column (no database change)."""
    earlier = next((m.get("content", "") for m in reversed(history) if m.get("role") == "user"), "")
    if earlier and (refers_back(message) or not is_new_question(message)):
        return f"{message}\n\n(follow-up; the previous message was: {_cut(earlier, 1500)})"
    return message


# --- What the AI is shown ---

def _cut(text: str, limit: int) -> str:
    text = text.strip()
    return text if len(text) <= limit else text[:limit].rsplit(" ", 1)[0] + " … [shortened]"


def history_for_ai(message: str, history: list[dict]) -> list[dict]:
    """The recent conversation for the AI tutor, or [] when this message starts a new topic.

    - A complete question that doesn't lean on what came before ("What is momentum?") starts a new topic: no history.
    - Otherwise the last EXCHANGES_FOR_AI exchanges, each cut short; a checked reply is replaced by its labelled
      summary, so the AI sees the checked numbers but not pages of working; at most HISTORY_CHARS in all.
    """
    # A practice request always gets the conversation: "Give me a question to try" means on the topic being
    # discussed (found live on 19 Nov 2026: without it the AI set a thrown-ball question after a talk on acceleration).
    if not history or (is_new_question(message) and not refers_back(message) and student_attempt(message) is None
                       and not WANTS_PRACTICE.search(message) and not same_subject(message, history)):
        return []
    turns: list[dict] = []
    for m in history:
        if m.get("role") == "user":
            turns.append({"role": "user", "content": _cut(m.get("content", ""), USER_CHARS)})
        elif m.get("role") == "assistant":
            content = m.get("summary") or _cut(m.get("content", ""), REPLY_CHARS)
            turns.append({"role": "assistant", "content": content})
    turns = turns[-2 * EXCHANGES_FOR_AI:]
    while turns and turns[0]["role"] != "user":
        turns.pop(0)
    while turns and sum(len(t["content"]) for t in turns) > HISTORY_CHARS:
        turns = turns[2:]
    return turns


def checked_summary(problem: str, reading: Reading, solution) -> str:
    """One line the AI sees instead of the solver's full working, e.g. "[Checked by PhysicsMind's solver] Problem:
    … Results: maximum height = 20.41 m." The AI's instructions say never to change these numbers."""
    results = []
    for ask in reading.asks or [HEIGHT]:
        if ask == HEIGHT:
            results.append(f"maximum height = {solution.rise:.2f} m above the launch point")
        elif ask == T_TOP:
            results.append(f"time to reach the top = {solution.time_to_top:.2f} s")
        elif ask == T_FLIGHT:
            results.append(f"time of flight = {solution.time_of_flight:.2f} s")
        elif ask == RANGE:
            results.append(f"horizontal range = {solution.range:.2f} m")
    return (f"[Checked by PhysicsMind's solver, not by the AI] Problem: {_cut(problem, 400)} "
            f"Results: {'; '.join(results)}. g = {_show(reading.g)} m/s².")


def checked_values(reading: Reading, solution) -> dict[str, float]:
    values = {}
    for ask in reading.asks or [HEIGHT]:
        values[ask] = {HEIGHT: solution.rise, T_TOP: solution.time_to_top, T_FLIGHT: solution.time_of_flight,
                       RANGE: solution.range}[ask]
    return values
