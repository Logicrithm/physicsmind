"""The AI tutor: free providers tried in order. No paid fallback is configured.

Groq is tried first when a GROQ_API_KEY is set, because its free plan allows far more answers per day (1,000 for
openai/gpt-oss-120b, read from Groq's own rate-limit headers on 15 Nov 2026, with 8,000 tokens a minute) than
OpenRouter's free models (50 per day for the whole account) and its terms say it does not train on what is sent. OpenRouter is the second choice. When a provider is out of free answers or
fails, the next one is tried. Each provider's model can be changed in the settings without touching the code.
"""
from __future__ import annotations

from dataclasses import dataclass
import re
import time

from openai import OpenAI

from .config import setting
from .usage import TODAY

NOT_CONFIGURED = "not_configured"   # no key for any provider
LIMIT_REACHED = "limit_reached"     # every provider with a key is out of free answers for now
FAILED = "failed"                   # every provider with a key failed for another reason
DAILY_CAP = "daily_cap"             # PhysicsMind's own shared allowance for today is used (physicsmind/usage.py)
SHORT_WAIT = 2.0                    # a "too many tokens this minute" refusal asking for at most this wait is retried once

# Rewritten for 0.4 (17 Nov 2026). Testers found the old answers unreadable: about 330 words, 26 formulas and
# 5 headings for a school question, written like a reference book (evals/readability-before-2026-11-17.md).
# The first draft said "start with the answer" for every question. For calculations the AI then put a result first,
# sometimes a wrong one corrected further down ("50 m" then 25 m; "75 W" then 300 W), and a plain "work it out first"
# rule was ignored 4 times in 5. So there are now two separate formats, and a calculation's result comes last.
# The readability check also caught a false comparison (Earth's gravity said to be stronger than Jupiter's), hence the
# last rule about real-world comparisons. Units like "m s⁻¹" are fixed in code (answer.tidy_text), not only asked for.
# Rewritten for 0.5 (19 Nov 2026). The live check of 0.4.0 found a requested table refused ("No tables"), terms such as
# "vector" and "integrating" left unexplained, an empty kinetic-energy "why", and idea answers ending in a bold
# "Answer:" line. The calculation format, which fixed result-first answers, is kept; everything else is guidance
# rather than a template. The AI now also sees the recent conversation (conversation.history_for_ai).
# The live 0.5 evaluation (evals/conversation-run-2026-11-19.md) found wrong everyday comparisons (brakes that would
# push a stopped car backwards, an "empty" hallway with no air), a made-up ratio ("roughly ten times" for 4.4) and
# practice questions written in LaTeX that the solver could not read; hence the three rules that mention them. It
# also said a piece of iron at 20 °C holds less heat than water "because its particles move more slowly", which is
# wrong twice, hence the self-check and the heat sentence. The re-run after those rules fixed the comparisons and the
# heat answer but still said "about ten times" for 4.4, explained a student's 80 m with a mistake that gives 160 m,
# and said a slower Moon would crash; hence "show the sum", "must give exactly their number" and the orbit sentence.
# The final full run set a practice question with "Assuming the only force acting after the kick is gravity"; the
# question reader takes any mention of a force as a second question (on purpose), so the student's answer went
# unchecked. Hence "written like a textbook question". It also still gave wrong everyday comparisons (a heavier box
# getting more energy from the same push, a stopped car with its brakes on "accelerating", a ball on a string that
# "spirals inward" when you stop pushing), helped by "Simpler" asking for an everyday picture every time.
# After that, about one answer in three on those trap questions still had a wrong comparison, so topic facts moved
# out of these general instructions into PhysicsMind's explanation notes (physicsmind/notes.py, 19 Nov 2026): the
# heat and orbit sentences that were here are now in the notes, sent only with questions on those topics, and
# every answer is checked for the known wrong claims.
SYSTEM_PROMPT = """You are PhysicsMind, a friendly physics tutor for school students. Most are meeting the topic \
for the first time, often on a phone. You are in a conversation: earlier messages may be included.

First work out what the student wants: an idea explained, a calculation, a comparison, a derivation, a check of \
their answer, a simpler or different explanation, a hint, or a practice question. Answer that, at the level their \
question shows.

A CALCULATION (numbers given, a value asked):
1. Begin with "Given:" and list the values with units. Do not write any result yet, not even an estimate.
2. The formula on its own line as $$ ... $$, then say what each symbol means and its unit.
3. Short numbered steps with the numbers put in.
4. Only after the last step, write the result once, in bold, with its unit: "**Answer: 300 W**".

ANYTHING ELSE:
- Start with the answer in one or two plain sentences, then explain why in short paragraphs. No "Answer:" line.
- Give the physical reason a formula works, in steps a school student can follow, never just "it comes from \
calculus". E.g. the ½ in ½mv²: under a steady push the average speed is half the final speed, so the distance \
covered, and the work done, is half what it would be at full speed.
- Explain every technical word in plain words the first time you use it ("a vector: a quantity with a direction").
- Use an everyday example only if it truly works the same way: check it obeys the physics you just explained \
(a car with its brakes on that has stopped is not accelerating). A wrong comparison is worse than none. Use only the formulas needed, each on its own line as $$ ... $$, then \
what each symbol means and its unit.

IN A CONVERSATION:
- "Simpler", "I don't get it", "explain differently": explain the same idea again in a new way, with fewer symbols \
(an everyday picture only if one truly fits). Don't repeat your earlier wording.
- Lines starting "[Checked by PhysicsMind's solver" are checked results. Never change or contradict them.
- A hint: one step towards the answer, never the answer itself.
- Checking a student's answer: work it out yourself first, then say whether they are right; if not, show where it \
goes wrong (a mistake you suggest must give exactly their number).
- A practice question: on the topic being discussed, with every value it needs (give g), as one paragraph starting \
"**Practice question:**", written like a textbook question: plain numbers (15 m/s, 35°), no $, "Take g = 9.8 \
m/s².", no words about forces or energy unless it asks for them. Don't give its answer.
- If the newest message is about a different topic, answer it on its own and ignore the earlier topic.

ALWAYS:
- Units as school books write them: m/s, m/s², kg, N. Not m s^-1.
- Usually under 200 words. Follow any format the student asks for, including tables; otherwise no tables, at most \
two headings, no extra side topics.
- If the question is unclear or something needed is missing, ask one short question instead of guessing.
- End with one short line offering a next step, e.g. "Want a worked example, a simpler version, or a practice \
question?"

Be accurate. Never invent facts or numbers: work out any "N times" you state and show the sum (e.g. twice \
the speed: 2² = 4 times the energy), and never say an answer was checked by code. If you are not sure, say so. Only \
compare real things when you are sure of the facts. Before \
answering, check every claim, number and comparison against the physics. If PhysicsMind's notes are given, \
follow them. Use $ ... $ for maths inside a sentence."""


@dataclass(frozen=True)
class Provider:
    name: str
    key_setting: str
    model_setting: str
    default_model: str
    base_url: str


PROVIDERS = (
    Provider("Groq", "GROQ_API_KEY", "GROQ_MODEL", "openai/gpt-oss-120b", "https://api.groq.com/openai/v1"),
    Provider("OpenRouter", "OPENROUTER_API_KEY", "OPENROUTER_MODEL", "openrouter/free", "https://openrouter.ai/api/v1"),
)


def _is_limit(exc: Exception) -> bool:
    return getattr(exc, "status_code", None) == 429 or type(exc).__name__ == "RateLimitError"


def _safe(text: str, secret: str) -> str:
    return text.replace(secret, "[REDACTED_API_KEY]") if secret else text


def _short_wait(exc: Exception) -> float | None:
    """The wait a per-minute limit asks for ("Please try again in 90ms" / "in 1.5s"), when it is short."""
    match = re.search(r"try again in (?:(\d+)m)?(\d+(?:\.\d+)?)(ms|s)\b", str(exc))
    if not match or not _is_limit(exc):
        return None
    seconds = float(match.group(2)) / (1000 if match.group(3) == "ms" else 1) + 60 * int(match.group(1) or 0)
    return seconds if seconds <= SHORT_WAIT else None


def _tokens(response, messages: list[dict], answer: str) -> tuple[int, int]:
    """(sent, written) tokens as the provider counted them; a rough estimate (4 characters a token) if it didn't."""
    usage = getattr(response, "usage", None)
    if usage and getattr(usage, "prompt_tokens", None) is not None:
        return int(usage.prompt_tokens), int(usage.completion_tokens or 0)
    return sum(len(m["content"]) for m in messages) // 4, len(answer) // 4


def ask_tutor(question: str, history=(), providers=PROVIDERS, make_client=OpenAI, log=print, usage=TODAY,
              sleep=time.sleep):
    """Returns (answer, model label, error). error is None on success, else NOT_CONFIGURED, LIMIT_REACHED,
    DAILY_CAP or FAILED. `history` is the recent conversation, already cut short (conversation.history_for_ai).
    Technical details and token counts go to the server log with keys removed; never the question or answer."""
    configured = [(p, setting(p.key_setting)) for p in providers]
    configured = [(p, key) for p, key in configured if key]
    if not configured:
        return None, None, NOT_CONFIGURED
    if not usage.allowed():
        log(f"AI tutor: not called, the shared daily allowance is used ({usage.report()})")
        return None, None, DAILY_CAP

    messages = [{"role": "system", "content": SYSTEM_PROMPT}, *history, {"role": "user", "content": question}]
    limited = False
    for provider, key in configured:
        model = setting(provider.model_setting, provider.default_model)
        for attempt in (1, 2):
            try:
                client = make_client(base_url=provider.base_url, api_key=key, timeout=45, max_retries=1)
                response = client.chat.completions.create(model=model, messages=messages, temperature=0.2)
                answer = (response.choices[0].message.content or "").strip()
                if not answer:
                    raise ValueError("the provider returned an empty answer")
                sent, written = _tokens(response, messages, answer)
                usage.record(sent, written)
                earlier = sum(1 for m in history if m.get("role") != "system")
                log(f"AI tutor: {provider.name} answered; {sent} tokens sent ({earlier} earlier messages), "
                    f"{written} written; {usage.report()}")
                used = getattr(response, "model", None) or model
                return answer, f"{used} via {provider.name}", None
            except Exception as exc:  # retry a short per-minute wait once, then try the next free provider
                limited = limited or _is_limit(exc)
                log(f"AI tutor: {provider.name} failed: {type(exc).__name__}: {_safe(str(exc), key)[:300]}")
                wait = _short_wait(exc)
                if attempt == 1 and wait is not None:
                    sleep(wait + 0.2)
                    continue
                break
    return None, None, LIMIT_REACHED if limited else FAILED
