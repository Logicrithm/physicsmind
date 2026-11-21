r"""Checking the sums in an AI reply (0.5.0, 19 Nov 2026).

The live 0.5 evaluation found the AI writing a correct expression and a wrong result: "(650 nm / 450 nm)⁴ ≈ 10" and
"(700/450)⁴ ≈ 10" in four answers out of four to "Why is the sky blue?" (the values are 4.4 and 5.9). A rule in its
instructions did not stop it. So code now works out every sum in a reply that is written with numbers only
("(650/450)^4 ≈ 10", "\frac{900}{19.6} = 45.9", "20 × 4 = 80"), and names the ones that are clearly wrong.

What this does NOT do: it can't check a number given without its sum ("about 100 times"), a formula with letters
in it, or whether the right formula was used. It only reports mistakes; finding none is never shown as "checked".
"""
from __future__ import annotations

import ast
from dataclasses import dataclass
import math
import operator
import re

TOLERANCE = 0.2          # a result more than 20% away from the true value is reported
_SPLIT = re.compile(r"\s*(?:=|≈|\\approx|\\simeq|~=|≃)\s*")
_UNITS = r"(?:nm|mm|cm|km|m/s²|m/s\^2|m/s|m²|m|s|kg|N|J|W|V|A|Hz|Ω)"


@dataclass
class WrongSum:
    written: str     # the sum, written plainly: "(650/450)^4"
    claimed: float
    actual: float

    def sentence(self) -> str:
        return f"{self.written} is about {_short(self.actual)}, not {_short(self.claimed)}"


def wrong_sums(text: str) -> list[WrongSum]:
    found, seen = [], set()
    for part in _candidates(text):
        sides = _SPLIT.split(part)
        for left, right in zip(sides, sides[1:]):
            sum_text = _trailing_sum(left)
            claimed_text = _leading_sum(right)
            if not sum_text or not claimed_text or not re.search(r"[-+*/]", sum_text.lstrip("-")):
                continue
            if len(re.findall(r"\d+(?:\.\d+)?", sum_text)) < 2:
                continue
            actual, claimed = _value(sum_text), _value(claimed_text)
            if actual is None or claimed is None or claimed == 0 and actual == 0:
                continue
            if abs(claimed - actual) > TOLERANCE * max(abs(actual), abs(claimed)) and abs(claimed - actual) > 0.06:
                written = _readable(sum_text)
                if written not in seen:
                    seen.add(written)
                    found.append(WrongSum(written, claimed, actual))
    return found


def note(text: str) -> str:
    """A line to show under the AI reply when one of its sums is wrong; "" when none is found."""
    wrong = wrong_sums(text)
    if not wrong:
        return ""
    return ("*🔢 PhysicsMind's code found a calculation error in the AI's reply above: "
            + "; ".join(w.sentence() for w in wrong) + ". The rest of the reply is not checked.*")


# --- Turning written maths into plain sums ---

def _candidates(text: str) -> list[str]:
    """Each maths part ($...$, $$...$$) and each line of plain text, cleaned into Python-like arithmetic."""
    parts = re.findall(r"\$\$(.+?)\$\$|\$(.+?)\$", text, re.S)
    maths = [a or b for a, b in parts]
    plain = re.sub(r"\$\$.+?\$\$|\$.+?\$", " ; ", text, flags=re.S).splitlines()
    return [_clean(p) for p in maths + plain]


def _clean(s: str) -> str:
    s = re.sub(r"\s", " ", s)                                    # the AI writes "650\u202fnm" with narrow spaces
    s = s.replace("**", " ")                                     # Markdown bold
    # Units in maths, with their own power: "9.8\ \text{m/s}^2" is 9.8, not 9.8 squared; so is "\text{m/s}²"
    # (C06 in the 21 Nov live run: "9.8\ \text{m/s}² \times 0.5 = 4.9\ \text{m/s}²" was flagged as "48, not 24").
    s = re.sub(r"\\(?:text|mathrm|mathit|operatorname)\s*\{[^{}]*\}(?:\s*\^\s*(?:\{[^{}]*\}|-?\d)|\s*[²³])?", " ", s)
    s = re.sub(rf"(\d)\s*{_UNITS}(?:\s*(?:\^\s*\{{?-?\d\}}?|[²³]))?(?![A-Za-z])", r"\1 ", s)   # "650 nm" -> "650"
    s = re.sub(r"\\(?:left|right|displaystyle|tfrac|dfrac)", lambda m: "\\frac" if "frac" in m[0] else "", s)
    for _ in range(4):                                           # \frac{a}{b}, innermost first
        s = re.sub(r"\\frac\s*\{([^{}]*)\}\s*\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = re.sub(r"\\(?:times|cdot)|[×·⋅]", "*", s)
    s = s.replace("÷", "/").replace("−", "-").replace("–", "-")
    s = re.sub(r"\\[,;:! ]|~", " ", s)
    s = s.replace("²", "^2").replace("³", "^3").replace("⁴", "^4")
    s = re.sub(r"\^\s*\{([^{}]*)\}", r"^(\1)", s)
    s = s.replace("^", "**").replace("{", "(").replace("}", ")")
    return re.sub(r"(?<=\d),(?=\d{3}\b)", "", s)                  # 384,000 -> 384000


_ARITH = r"[0-9.\s()*/+\-]"


def _trailing_sum(left: str) -> str:
    match = re.search(rf"{_ARITH}+$", left)
    if not match:
        return ""
    start = match.start()
    sum_text = match.group().strip()
    sum_text = sum_text.lstrip("*/+) ")
    if start > 0 and re.match(r"[A-Za-z_^\\]", left[start - 1]) and not left[start].isspace():
        return ""                                                # "v_0**2": part of a formula with letters
    if start > 0 and left[start - 1] in "_^\\":
        return ""
    return sum_text if re.match(r"-?[\d(]", sum_text) else ""


def _leading_sum(right: str) -> str:
    match = re.match(rf"\s*-?\s*[\d(]{_ARITH}*", right)
    if not match:
        return ""
    sum_text = match.group().strip().rstrip("*/+-( .")
    following = right[match.end():match.end() + 1]
    if following and re.match(r"[A-Za-z_\\]", following) and not right[match.end() - 1].isspace():
        return ""                                                # "2g": a number times a letter
    return sum_text


_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.Pow: operator.pow}


def _value(sum_text: str) -> float | None:
    """The value of a sum of plain numbers, or None if it isn't one (never runs anything else)."""
    if sum_text.count("(") != sum_text.count(")"):
        return None
    try:
        tree = ast.parse(sum_text, mode="eval")
    except SyntaxError:
        return None

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            value = ev(node.operand)
            return -value if isinstance(node.op, ast.USub) else value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
            a, b = ev(node.left), ev(node.right)
            if isinstance(node.op, ast.Pow) and (abs(b) > 30 or abs(a) > 1e12):
                raise ValueError("too big")
            return _OPS[type(node.op)](a, b)
        raise ValueError("not arithmetic")

    try:
        value = ev(tree)
    except (ValueError, ZeroDivisionError, OverflowError, TypeError):
        return None
    return value if math.isfinite(value) else None


def _readable(sum_text: str) -> str:
    s = re.sub(r"\s+", "", sum_text).replace("**", "^").replace("*", " × ")
    for _ in range(3):
        s = re.sub(r"\(\(([^()]*)\)\)", r"(\1)", s)
        s = re.sub(r"\((-?\d+(?:\.\d+)?)\)", r"\1", s)
    return s


def _short(x: float) -> str:
    if x != 0 and (abs(x) >= 1e6 or abs(x) < 1e-3):
        return f"{x:.3g}"
    return f"{x:.3g}" if abs(x) < 100 else f"{x:,.0f}"
