"""Decides who answers a question and writes the reply.

1. The question reader checks whether the solver can answer it with certainty.
2. Solvable: the solver answers, with every step, the quantities it read and its assumptions.
3. Unclear: no number is given. The reply says exactly what is missing, and the AI is not called.
4. Anything else goes to the AI tutor, labelled as unchecked, unless this visit's AI questions are used up.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import re

from .arithmetic import note as arithmetic_note
from .coaching import check_attempt, hint, hint_target, hints_given
from .conversation import (ATTEMPT_CHECK, HINT, WANTS_HINT, WANTS_PRACTICE, WANTS_SOLUTION, checked_summary,
                           history_for_ai,
                           merged_clarification, practice_question, problem_in_play, student_attempt)
from .notes import check as check_claims, choose as choose_notes, correction_note, instructions as notes_instructions
from .notes import CHECKED_CORRECTION, label as notes_label, remove_forged_lines
from .projectile import solve_projectile
from .reader import HEIGHT, NOT_MINE, RANGE, SOLVABLE, T_FLIGHT, T_TOP, UNCLEAR, Reading, _show, read_question
from .tutor import DAILY_CAP, LIMIT_REACHED, NOT_CONFIGURED, ask_tutor

SOLVER, CLARIFICATION, AI_TUTOR, AI_UNAVAILABLE = "solver", "clarification", "ai_tutor", "ai_unavailable"
AI_LIMIT = "ai_limit"  # this visitor has used their AI questions for the visit; the AI was not called
TOO_LONG = "too_long"  # refused before anything ran, so one pasted essay can't use up the shared AI allowance

MAX_QUESTION_CHARS = 1500  # a long textbook question is about 600 characters
TOO_LONG_TEXT = (f"That message is too long for me (the limit is {MAX_QUESTION_CHARS} characters). Please send just the "
                 "physics question, and split a long problem into its parts.")

SOLVER_STILL_WORKS = ("Checked projectile questions (maximum height, time to the top, time of flight, range) still work, "
                      "and so do hints and checking your answers to them, because they don't need the AI.")
UNAVAILABLE_TEXT = {
    NOT_CONFIGURED: ("I'm ready to help! The AI tutor isn't connected yet, so I can't answer general physics questions "
                     "here. " + SOLVER_STILL_WORKS + "\n\nTo connect it on your own computer, add a free Groq or OpenRouter "
                     "API key to the `.env` file. See README.md."),
    LIMIT_REACHED: ("The free AI tutor has used up its answers for now. Free AI plans allow only a limited number of "
                    "answers a day, shared by everyone using PhysicsMind. " + SOLVER_STILL_WORKS +
                    " Please try your question again later or tomorrow."),
    DAILY_CAP: ("PhysicsMind has used today's shared allowance of AI answers, so the AI tutor is resting until "
                "tomorrow (UTC). " + SOLVER_STILL_WORKS + " Your conversation is still here, so you can carry on "
                "with those now."),
}
FAILED_TEXT = ("The AI tutor couldn't be reached just now, so I can't answer this one. " + SOLVER_STILL_WORKS +
               " Please try again in a minute.")
AI_LIMIT_TEXT = ("You've used the AI-tutor questions for this visit; each visit gets a few so the free daily allowance "
                 "lasts for everyone testing PhysicsMind. " + SOLVER_STILL_WORKS)


@dataclass
class Answer:
    text: str
    source: str          # shown under the answer
    response_type: str   # saved with feedback, so a wrong answer can be traced to the part that gave it
    verification: str
    used_ai: bool = False  # the AI tutor was asked (it counts towards the visit's allowance)
    # 0.5.0: what the conversation needs to remember about this reply (see physicsmind/conversation.py)
    problem: str = ""    # the complete problem this reply is about; "" when there is none
    summary: str = ""    # a short labelled line the AI sees instead of a checked reply's full working
    ask: str = ""        # the quantity a checked attempt was compared with, so a hint helps with that one


CHECKED = "checked: SymPy result matches the direct formula"
SOLVER_SOURCE = "PhysicsMind solver (SymPy)"


def make_answer(question: str, tutor=ask_tutor, ai_allowed: bool = True, history: list[dict] | None = None) -> Answer:
    """The reply to one message. `history` is the conversation so far (the app's messages, without this one).

    In order: a reply to a clarifying question is joined to the question it answers; a request for a hint or the
    worked solution, or a student's attempt, about a problem the solver can solve is answered by code; a complete
    question goes to the reader as always; anything else goes to the AI tutor with the recent conversation.
    The reader and the solver only ever see one complete problem text."""
    history = history or []
    # Checked here as well as in the chat box, because a modified browser can skip the chat box's own limit.
    if len(question) > MAX_QUESTION_CHARS:
        return Answer(TOO_LONG_TEXT, "PhysicsMind", TOO_LONG, "not answered: message too long")

    merged = merged_clarification(question, history)
    if merged:
        combined, reading = merged
        return _from_reading(combined, reading, read_as=True)

    problem = problem_in_play(history)
    solved = _solve(problem) if problem else None
    if solved:
        reading, solution = solved
        if WANTS_SOLUTION.search(question):
            return Answer(f"*The worked solution, checked by PhysicsMind's solver, for:* {problem}\n\n"
                          + explain(reading, solution), SOLVER_SOURCE, SOLVER, CHECKED, problem=problem,
                          summary=checked_summary(problem, reading, solution))
        if WANTS_HINT.search(question) and student_attempt(question) is None:
            level = hints_given(history, problem) + 1
            target = hint_target(history, problem)
            return Answer(hint(reading, solution, level, target), "PhysicsMind solver's method", HINT,
                          "hint from the checked method; no answer given", problem=problem, ask=target or "")
        attempt = student_attempt(question)
        if attempt:
            text, ask = check_attempt(attempt, problem, reading, solution)
            return Answer(text, "PhysicsMind solver (SymPy)", ATTEMPT_CHECK,
                          "checked: compared with the solver's checked result", problem=problem,
                          summary=f"[Checked by PhysicsMind's solver] The student answered {attempt.written}. "
                                  + text.split("\n\n", 1)[-1].split(" Want a")[0],
                          ask=ask or "")

    reading = read_question(question)
    if reading.status in (SOLVABLE, UNCLEAR) and not WANTS_PRACTICE.search(question):
        return _from_reading(question, reading)

    note = ""
    if reading.on_topic and reading.status == NOT_MINE:
        note = (f"*The checked solver doesn't answer this one because {reading.reasons[0]}. "
                f"The AI tutor answers instead, and its numbers are not checked.*\n\n")
    if not ai_allowed:
        return Answer(note + AI_LIMIT_TEXT, "PhysicsMind", AI_LIMIT, "not answered: visit's AI questions used",
                      problem=problem)
    context = history_for_ai(question, history)
    # PhysicsMind's explanation notes (physicsmind/notes.py, docs/explanation-library.md): the facts and checked
    # examples for this topic go to the AI as an extra instruction, and its answer is checked for known wrong claims.
    chosen = choose_notes(question, context) if NOTES_FOR_STUDENTS else []
    answer, model, error = tutor(question, _with_notes(notes_instructions(chosen), context))
    if error:
        return Answer(note + UNAVAILABLE_TEXT.get(error, FAILED_TEXT), model or "Not connected", AI_UNAVAILABLE,
                      "not answered: AI tutor unavailable", used_ai=error != NOT_CONFIGURED, problem=problem)
    answer = remove_forged_lines(answer)
    findings = _findings(answer)
    rewritten = False
    if findings:
        # Asked once more, told exactly which sentence was wrong and why. If the AI can't be reached, or still says
        # it, the first or second answer is shown with the correction from the notes underneath.
        again, model_again, error_again = tutor(question, _with_notes(notes_instructions(chosen, findings), context))
        if not error_again:
            answer, model, rewritten = remove_forged_lines(again), model_again, True
            findings = _findings(answer)
    # Units are tidied again after streamlit_math: "m s\(^{-1}\)" only becomes "m s$^{-1}$" there (live run, 19 Nov).
    text = note + _school_units(streamlit_math(tidy_text(answer)))
    sums_note = arithmetic_note(answer)   # a sum the AI got wrong, worked out by code (physicsmind/arithmetic.py)
    if sums_note:
        text += "\n\n" + sums_note
    if findings:
        text += "\n\n" + correction_note(findings)
    # Which problem the conversation is about after this reply: a practice question the AI just set; else the same
    # problem if this was a follow-up; else none (a new topic), so an older problem can't be checked by mistake.
    follows_on = bool(context) and bool(problem)
    new_problem = practice_question(answer) or (problem if follows_on else "")
    if follows_on and solved:
        reading, solution = solved
        text += ("\n\n*✅ PhysicsMind's checked result for this problem: "
                 + checked_summary(problem, reading, solution).split("Results: ", 1)[1]
                 + " Any other number in the reply above comes from the AI and is not checked.*")
    verification = f"{AI_VERIFICATION}; {notes_label(chosen)}" if NOTES_FOR_STUDENTS else AI_VERIFICATION
    if rewritten:
        verification += "; rewritten once after a known wrong claim"
    return Answer(text, model or "unknown", AI_TUTOR, verification, used_ai=True, problem=new_problem)


AI_VERIFICATION = "LLM response; not independently verified"

# Explanation notes for students: OFF (owner's decision, 4 Dec 2026). The notes are drafts that no teacher has
# reviewed, and the runs so far (evals/conversation-review-2026-11-21.md) were not set up to show whether AI answers
# are better with or without them. While off, no note is sent to the AI and no note text is shown to the student.
# The safeguards that are not notes stay on: lines that fake PhysicsMind's checked marks are removed, and an answer
# whose wording matches CLAIMS_CHECKED (a claim to be checked by PhysicsMind) is corrected.
NOTES_FOR_STUDENTS = False


def _findings(answer: str) -> list:
    """Sentences to correct under an AI answer: every known wrong claim when the notes are on; otherwise only a
    claim that the answer was checked by PhysicsMind."""
    found = check_claims(answer)
    return found if NOTES_FOR_STUDENTS else [f for f in found if f.correction == CHECKED_CORRECTION]


def _with_notes(instructions: str, context: list[dict]) -> list[dict]:
    """The notes go first, as a second instruction message, then the recent conversation."""
    return ([{"role": "system", "content": instructions}] if instructions else []) + list(context)


def _solve(problem: str):
    """(reading, solution) when the checked solver can answer this problem, else None."""
    reading = read_question(problem)
    if reading.status != SOLVABLE:
        return None
    solution = solve_projectile(reading)
    return (reading, solution) if solution.ok else None


def _from_reading(problem: str, reading: Reading, read_as: bool = False) -> Answer:
    """The reply for a complete problem text the reader has read: solved, or a clarifying question."""
    prefix = f"*I read this as:* {problem}\n\n" if read_as else ""
    if reading.status == SOLVABLE:
        solution = solve_projectile(reading)
        if solution.ok:
            return Answer(prefix + explain(reading, solution), SOLVER_SOURCE, SOLVER, CHECKED, problem=problem,
                          summary=checked_summary(problem, reading, solution))
        return Answer(prefix + "I understood the question but couldn't confirm the answer, so I won't give a number. "
                      + solution.problem, "PhysicsMind solver", CLARIFICATION,
                      "no number given: calculation could not be checked")
    return Answer(prefix + clarify(reading), "PhysicsMind question check", CLARIFICATION,
                  "no number given: question unclear", problem=problem)


_POWER = {"¹": "", "²": "²", "1": "", "2": "²"}
_UNIT_PLAIN = re.compile(r"\b(km|cm|m)\s?[·⋅]?\s?(s|h)⁻([¹²])")
_UNIT_LATEX = re.compile(r"\\(text|mathrm)\{\s*(km|cm|m)\s*(?:\\,|\\ |~|\s)?\s*(s|h)\s*\}\s*\^\s*\{\s*-\s*([12])\s*\}")
_UNIT_LATEX_INSIDE = re.compile(r"\\(text|mathrm)\{\s*(km|cm|m)\s*(?:\\,|\\ |~|\s)?\s*(s|h)\s*\^\s*\{\s*-\s*([12])\s*\}\s*\}")
_PER_AREA = re.compile(r"\b(N|kg|J)\s?[·⋅]?\s?m⁻([²³])")   # "N m⁻²", "kg m⁻³" (K10 in the live 0.5 run)
_UNIT_SPLIT = re.compile(r"\b(km|cm|m)\s(s|h)\$\^\{-([12])\}\$")   # "m s$^{-1}$": the power alone in maths


def _school_units(text: str) -> str:
    text = _UNIT_PLAIN.sub(lambda m: f"{m[1]}/{m[2]}{_POWER[m[3]]}", text)
    latex = lambda m: f"\\{m[1]}{{{m[2]}/{m[3]}}}" + ("^2" if m[4] == "2" else "")  # noqa: E731
    text = _UNIT_LATEX.sub(latex, text)
    text = _UNIT_LATEX_INSIDE.sub(latex, text)
    text = _UNIT_SPLIT.sub(lambda m: f"{m[1]}/{m[2]}{_POWER[m[3]]}", text)
    return _PER_AREA.sub(lambda m: f"{m[1]}/m{m[2]}", text)


def tidy_text(text: str) -> str:
    """Small writing habits of the AI that show up as stray symbols (testers' answers, 15 Nov 2026):
    - LaTeX-style quotes: “diluted’’ and ``word'' become “diluted” and “word”;
    - a line starting "*Word" with no closing "*" was meant as a list item, so it becomes "- Word"
      (a line such as "*whole sentence in italics*" is left alone);
    - a line "* $a$ is the acceleration.*" was meant as an italic note, not a list item ending in "*", so the
      space after the first "*" goes (0.4 readability check, 17 Nov 2026);
    - units written the university way become the school way: "m s⁻¹" → "m/s", "m s⁻²" → "m/s²", "km h⁻¹" → "km/h",
      also in LaTeX ("\text{m s}^{-2}" → "\text{m/s}^2"). The instructions ask for this, but 5 of 10 answers in the
      0.4 readability check still used "m s⁻¹"."""
    text = _school_units(text)
    text = text.replace("’’", "”").replace("``", "“")
    text = re.sub(r"“([^”\n]{1,80}?)''", r"“\1”", text)
    fixed = []
    for line in text.split("\n"):
        stripped = line.lstrip()
        indent = line[:len(line) - len(stripped)]
        singles = stripped.replace("**", "").count("*")
        if re.match(r"\*[A-Za-z0-9(“\"]", stripped) and singles % 2 == 1:
            line = indent + "- " + stripped[1:]
        elif re.fullmatch(r"\* +(\S.*\S)\*\s*", stripped) and singles == 2:
            line = indent + "*" + re.fullmatch(r"\* +(\S.*\S)\*\s*", stripped).group(1) + "*"
        fixed.append(line)
    return "\n".join(fixed)


def streamlit_math(text: str) -> str:
    r"""Many models write maths as \( ... \) and \[ ... \]. Streamlit only renders $ ... $ and $$ ... $$, so without
    this a student sees "J C(^{-1})" instead of the formula (found in the running app on 15 Nov 2026).

    Every display formula becomes a real maths block: "$$" alone on a line, the formula on one line, "$$" alone on
    a line. Streamlit starts a block only at a line holding nothing but "$$": "$$v_x = ..." followed by more lines
    lost its first line and never closed, so the rest of the answer showed as raw symbols (testers' feedback,
    15 Nov 2026), and "$$...$$" on one line is drawn as inline maths, where \tag and aligned equations fail.
    The block keeps the indent of its line, so a formula inside a numbered step stays inside that step.
    """
    def block(match: re.Match) -> str:
        latex = _one_line(match.group(1) if match.group(1) is not None else match.group(2))
        line_start = text.rfind("\n", 0, match.start()) + 1
        indent = re.match(r"[ \t]*", text[line_start:]).group()
        if text[line_start:].lstrip().startswith("|"):
            # Inside a table row a block would split the row over several lines and break the table (a requested
            # table in the live 0.5 evaluation, 19 Nov 2026), so the formula stays inline there.
            return f"${latex}$"
        return f"\n\n{indent}$$\n{indent}{latex}\n{indent}$$\n\n"

    converted = DISPLAY_MATH.sub(block, text)
    converted = re.sub(r"\n[ \t]*\n(?:[ \t]*\n)+", "\n\n", converted).strip("\n")  # no runs of empty lines
    return re.sub(r"\\\((.+?)\\\)", lambda m: f"${_one_line(m.group(1))}$", converted, flags=re.S)


# \[ ... \] (but not the "\\[2pt]" line break inside aligned maths) or the model's own $$ ... $$.
DISPLAY_MATH = re.compile(r"(?<!\\)\\\[(.+?)\\\]|\$\$(.+?)\$\$", re.S)


def _one_line(latex: str) -> str:
    """A formula on one line. A LaTeX comment (% to the end of the line) is dropped first, or joining would hide the rest."""
    lines = (re.sub(r"(?<!\\)%.*", "", line).strip() for line in latex.splitlines())
    return " ".join(line for line in lines if line)


def clarify(reading: Reading) -> str:
    lines = ["I want to get this right, so I haven't calculated anything yet. I need you to clear this up:", ""]
    lines += [f"- {reason}" for reason in reading.reasons]
    if reading.understood:
        lines += ["", "**What I understood so far**", ""] + [f"- {item}" for item in reading.understood]
    lines += ["", "Just reply with that detail (for example “straight up” or “at 30°”) and I'll solve it step by step."]
    return "\n".join(lines)


def explain(reading: Reading, solution) -> str:
    asks = reading.asks or [HEIGHT]
    several = len(asks) > 1
    g, upward, h0 = reading.g, solution.upward_speed, reading.launch_height
    G, UY = _show(g), _show(upward)
    lines = ["**What I understood**", ""] + [f"- {item}" for item in reading.understood]
    lines += [f"- {note}" for note in reading.notes]
    lines += ["", "**Method**", ""]
    if reading.horizontal_launch:
        lines += ["Thrown horizontally, it starts with no upward speed: gravity pulls it down from the moment it leaves, "
                  "while its sideways speed stays the same.", "",
                  rf"$$u_x = u = {_show(solution.sideways_speed or reading.speed.value)}\ \text{{m/s}}, \qquad u_y = 0$$", ""]
    elif asks == [HEIGHT]:
        lines += ["At the highest point the object stops rising, so its vertical velocity there is zero. "
                  "Only the upward part of the launch speed lifts it; any sideways part doesn't change the height.", ""]
    else:
        lines += ["Gravity only changes the up-and-down motion: the upward speed drops by g every second, while the "
                  "sideways speed stays the same. So the two motions are worked out separately.", ""]
    if not reading.horizontal_launch and reading.vertical_speed is None and reading.speed is not None and reading.angle is not None:
        u, degrees = _show(reading.speed.value), _show(math.degrees(reading.angle))
        trig = r"\sin" if reading.angle_from == "horizontal" else r"\cos"
        lines += [f"Upward part of the launch speed (angle measured from the {reading.angle_from}):", "",
                  rf"$$u_y = u{trig}\theta = {u} \times {trig} {degrees}^\circ = {UY}\ \text{{m/s}}$$", ""]
        if RANGE in asks:
            side = r"\cos" if reading.angle_from == "horizontal" else r"\sin"
            lines += ["Sideways part:", "",
                      rf"$$u_x = u{side}\theta = {u} \times {side} {degrees}^\circ = {_show(solution.sideways_speed)}\ \text{{m/s}}$$", ""]
    elif reading.vertical_speed is None and reading.speed is None:
        t = _show(reading.time_to_top.value)
        lines += ["It takes the given time for gravity to bring the upward speed to zero:", "",
                  rf"$$v = u_y - gt \;\Rightarrow\; u_y = gt = {G} \times {t} = {UY}\ \text{{m/s}}$$", ""]

    if HEIGHT in asks:
        rise = solution.rise
        if several:
            lines += ["**Maximum height**", "", "At the highest point its upward speed is zero.", ""]
        lines += [r"Using $v^2 = u^2 + 2as$ upward, with $v = 0$ at the top and $a = -g$:", "",
                  r"$$0 = u_y^2 - 2gh \;\Rightarrow\; h = \frac{u_y^2}{2g}$$", "",
                  rf"$$h = \frac{{({UY})^2}}{{2 \times {G}}} = {rise:.2f}\ \text{{m}}$$", ""]
        if solution.above_ground is not None:
            lines += [f"It starts {_show(h0)} m above the ground, so its highest point is "
                      f"{_show(h0)} + {rise:.2f} = {solution.above_ground:.2f} m above the ground.", ""]
    if T_TOP in asks:
        lines += ["**Time to reach the top**", "",
                  r"Its upward speed falls to zero at the top. Using $v = u + at$ with $v = 0$ and $a = -g$:", "",
                  rf"$$0 = u_y - gt \;\Rightarrow\; t = \frac{{u_y}}{{g}} = \frac{{{UY}}}{{{G}}} = {solution.time_to_top:.2f}\ \text{{s}}$$", ""]
    if T_FLIGHT in asks or RANGE in asks:
        T = solution.time_of_flight
        lines += ["**Time of flight**" if T_FLIGHT in asks else "**Time in the air (needed for the range)**", ""]
        if h0 > 0:
            lines += [rf"It lands on the ground, {_show(h0)} m below where it started, so its vertical displacement is "
                      r"$s = -h_0$. Using $s = ut + \tfrac{1}{2}at^2$ with $a = -g$:", "",
                      r"$$-h_0 = u_yT - \tfrac{1}{2}gT^2$$", "",
                      "This has two solutions; the negative one would be before the launch, so the positive one is used:", ""]
            if upward == 0:
                lines += [r"With $u_y = 0$ this is", "",
                          rf"$$T = \sqrt{{\frac{{2h_0}}{{g}}}} = \sqrt{{\frac{{2 \times {_show(h0)}}}{{{G}}}}} = {T:.2f}\ \text{{s}}$$", ""]
            else:
                lines += [rf"$$T = \frac{{u_y + \sqrt{{u_y^2 + 2gh_0}}}}{{g}} = \frac{{{UY} + \sqrt{{{UY}^2 + 2 \times {G} \times {_show(h0)}}}}}{{{G}}}"
                          rf" = {T:.2f}\ \text{{s}}$$", ""]
        else:
            lines += [r"It lands back at the height it started from, so its vertical displacement is zero. "
                      r"Using $s = ut + \tfrac{1}{2}at^2$ with $a = -g$:", "",
                      rf"$$0 = u_yT - \tfrac{{1}}{{2}}gT^2 \;\Rightarrow\; T = \frac{{2u_y}}{{g}} = \frac{{2 \times {UY}}}{{{G}}} = {T:.2f}\ \text{{s}}$$", "",
                      "(The other solution, T = 0, is the moment it is launched.)", ""]
    if RANGE in asks:
        where = " from the point directly below where it was launched" if h0 > 0 else ""
        lines += ["**Horizontal range**", "",
                  f"Nothing pushes it sideways, so it keeps its sideways speed for the whole flight. The distance along the ground{where}:", "",
                  rf"$$R = u_xT = {_show(solution.sideways_speed)} \times {_show(solution.time_of_flight)} = {solution.range:.2f}\ \text{{m}}$$", ""]

    if not several and HEIGHT in asks:
        if solution.above_ground is not None:
            lines += [f"**Answer: it rises {solution.rise:.2f} m above its launch point, reaching {solution.above_ground:.2f} m above the ground.**"]
        else:
            lines += [f"**Answer: {solution.rise:.2f} m** (above the launch point)"]
    else:
        lines += ["**Answer**", ""]
        if HEIGHT in asks:
            lines += [f"- Maximum height: **{solution.rise:.2f} m** above the launch point"
                      + (f", **{solution.above_ground:.2f} m** above the ground" if solution.above_ground is not None else "")]
        if T_TOP in asks:
            lines += [f"- Time to reach the top: **{solution.time_to_top:.2f} s**"]
        if T_FLIGHT in asks:
            lines += [f"- Time of flight: **{solution.time_of_flight:.2f} s**"]
        if RANGE in asks:
            lines += [f"- Horizontal range: **{solution.range:.2f} m**"]
    assumptions = list(reading.assumptions)
    assumptions.append("Air resistance is neglected, as the question says." if reading.air_resistance_neglected
                       else "Air resistance is neglected and g is constant, the standard assumptions for these formulas.")
    lines += ["", "**Assumptions**", ""] + [f"- {item}" for item in assumptions]
    lines += ["", f"*Checked: {'; '.join(_pairs(solution.checks))}.*"]
    return "\n".join(lines)


def _pairs(checks: list[str]) -> list[str]:
    """The checks come in pairs (SymPy, then the direct formula): "A and B; C and D"."""
    return [" and ".join(checks[i:i + 2]) for i in range(0, len(checks), 2)]


