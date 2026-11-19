"""Replies written by code, not the AI, for a problem the checked solver can solve (0.5.0, 19 Nov 2026):
checking a student's attempt, hints that follow the solver's own method, and the worked solution.

None of these call the AI, so they are free, never count towards the AI allowance, and are as reliable as the solver.
A hint never contains the final answer.
"""
from __future__ import annotations

from .conversation import KIND_OF, Attempt, matches
from .reader import ASK_NAMES, HEIGHT, RANGE, SI_UNIT, T_FLIGHT, T_TOP, Reading, _show

UNIT_WORDS = {"length": "a length (in metres)", "time": "a time (in seconds)", "speed": "a speed (in m/s)",
              "acceleration": "an acceleration (in m/s²)", "mass": "a mass (in kg)"}
OFFER = "Want a **hint**, or shall I **show the worked solution**? (Type “hint” or “show me the solution”.)"
NO_MORE_HINTS = ("That's every hint I have for this one. Type “show me the solution” and I'll go through it step by "
                 "step, or have another go and tell me your answer.")


def _value(ask: str, solution) -> float:
    return {HEIGHT: solution.rise, T_TOP: solution.time_to_top, T_FLIGHT: solution.time_of_flight,
            RANGE: solution.range}[ask]


def check_attempt(attempt: Attempt, problem: str, reading: Reading, solution) -> tuple[str, str | None]:
    """The reply, and which quantity the attempt was compared with (None when it couldn't be)."""
    asks = reading.asks or [HEIGHT]
    same_kind = [ask for ask in asks if KIND_OF[ask] == attempt.kind]
    header = f"*Checking your answer to:* {problem}\n\n"
    if not same_kind:
        wanted = " and ".join(f"{ASK_NAMES[a]}, {UNIT_WORDS[KIND_OF[a]]}" for a in asks)
        given = UNIT_WORDS.get(attempt.kind, "a different kind of quantity")
        return (header + f"Your answer {attempt.written} is {given}, but the question asks for {wanted}. "
                         f"Have another look at what is being asked. {OFFER}"), None
    right = [ask for ask in same_kind if matches(attempt, _value(ask, solution))]
    if right:
        ask = right[0]
        value = _value(ask, solution)
        unit = SI_UNIT[KIND_OF[ask]]
        exact = f"{value:.2f} {unit}"
        precise = "" if abs(attempt.value - value) <= 0.005 * max(abs(value), 1e-9) else (
            f" To two decimal places it is {exact}.")
        others = [ASK_NAMES[a] for a in asks if a != ask]
        more = f" The question also asks for {' and '.join(others)}: what do you get for that?" if others else ""
        return (header + f"✅ **Right.** {attempt.written} matches PhysicsMind's checked answer for "
                         f"{ASK_NAMES[ask]}.{precise}{more}"), ask
    names = " or ".join(ASK_NAMES[a] for a in same_kind)
    return (header + f"❌ **Not quite.** {attempt.written} isn't what the checked calculation gives for {names}. "
                     f"{OFFER}"), same_kind[0]


def _upward_part(reading: Reading) -> str:
    if reading.horizontal_launch:
        return " Thrown sideways, it starts with no upward speed at all."
    if reading.vertical_speed is None and reading.speed is not None and reading.angle is not None:
        trig = "sin" if reading.angle_from == "horizontal" else "cos"
        return (f" Only the upward part of the launch speed matters for the up-and-down motion: u {trig} θ "
                f"(θ measured from the {reading.angle_from}).")
    return ""


def hint(reading: Reading, solution, level: int, target: str | None = None) -> str:
    """Hint number `level` (1, 2, ...) for the asked quantity `target` (default: the first one asked)."""
    ask = target or (reading.asks or [HEIGHT])[0]
    g, h0 = _show(reading.g), reading.launch_height
    uy = _show(solution.upward_speed)
    if level == 1:
        text = {
            HEIGHT: "At the highest point it stops going up for an instant, so its upward speed there is zero. Which "
                    "equation of motion links the starting speed, the final speed, the acceleration and the distance, "
                    "without needing the time?",
            T_TOP: f"Gravity takes away {g} m/s of upward speed every second. At the top the upward speed has reached "
                   "zero. How many seconds does it take to lose all of it?",
            T_FLIGHT: ("Thrown sideways from a height, it falls just like a dropped object, because it starts with no "
                       "upward speed. Which equation gives the time to fall a height h from rest?") if reading.horizontal_launch
                      else (f"It ends {_show(h0)} m lower than where it started, so for the up-and-down motion its "
                            "displacement is −h₀. Use s = ut + ½at² for the vertical motion only, with a = −g.") if h0 > 0
                      else ("It lands at the same height it started from, so the way down takes exactly as long as the "
                            "way up. Find the time to reach the top first."),
            RANGE: "Sideways, nothing speeds it up or slows it down. So the distance along the ground is the sideways "
                   "speed × the time it spends in the air. Work out both of those.",
        }[ask]
        return f"💡 **Hint 1:** {text}{_upward_part(reading) if ask != RANGE else ''}"
    if level == 2:
        return f"💡 **Hint 2:** {_second_hint(ask, reading, solution, g, h0, uy)}"
    return NO_MORE_HINTS


def _second_hint(ask: str, reading: Reading, solution, g: str, h0: float, uy: str) -> str:
    """The formula with the student's own numbers, short of the result. Built only for the quantity asked about
    (a straight-up throw has no sideways speed, so the range hint must not be built for it)."""
    if ask == HEIGHT:
        return (rf"Use $v^2 = u_y^2 - 2gh$ with $v = 0$ at the top, so $h = \dfrac{{u_y^2}}{{2g}}$. Here the upward "
                rf"speed is $u_y = {uy}$ m/s and $g = {g}$ m/s². Put the numbers in.")
    if ask == T_TOP:
        return (rf"Use $v = u_y - gt$ with $v = 0$ at the top, so $t = \dfrac{{u_y}}{{g}}$, with $u_y = {uy}$ m/s and "
                rf"$g = {g}$ m/s².")
    if ask == T_FLIGHT:
        if reading.horizontal_launch:
            return (rf"Use $h_0 = \tfrac12 g T^2$, so $T = \sqrt{{\dfrac{{2h_0}}{{g}}}}$ with $h_0 = {_show(h0)}$ m and "
                    rf"$g = {g}$ m/s².")
        if h0 > 0:
            return (rf"Solve $-{_show(h0)} = {uy}\,T - \tfrac12 \times {g} \times T^2$ and keep the positive answer "
                    "(the negative one would be before it was thrown).")
        return rf"The time up is $\dfrac{{u_y}}{{g}}$ with $u_y = {uy}$ m/s; the whole flight is twice that."
    side = rf"The sideways speed is $u_x = {_show(solution.sideways_speed)}$ m/s. "
    if reading.horizontal_launch or h0 > 0:
        return side + (rf"The time in the air is the time to fall the {_show(h0)} m to the ground (work it out as for "
                       r"the time of flight), then $R = u_x T$.")
    return side + (rf"It lands at the starting height, so the time in the air is $T = \dfrac{{2u_y}}{{g}}$ with "
                   rf"$u_y = {uy}$ m/s. Then $R = u_x T$.")


def hints_given(history: list[dict], problem: str) -> int:
    """How many hints were already given for this problem, counting back until the problem changed."""
    count = 0
    for message in reversed(history):
        if message.get("role") != "assistant":
            continue
        if message.get("problem") != problem:
            break
        if message.get("response_type") == "hint":
            count += 1
    return count


def hint_target(history: list[dict], problem: str) -> str | None:
    """The quantity the student's last checked attempt on this problem was about, so the hint helps with that one."""
    for message in reversed(history):
        if message.get("role") != "assistant":
            continue
        if message.get("problem") != problem:
            break
        if message.get("ask"):
            return message["ask"]
    return None
