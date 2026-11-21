"""A shared daily allowance for the AI tutor, for everyone using this running app together (0.5.0, 19 Nov 2026).

Each visit already has its own allowance (AI_QUESTIONS_PER_VISIT), but reloading the page starts a new visit. This
counter is the safeguard behind it: once the app has used AI_TOKENS_PER_DAY tokens or AI_ANSWERS_PER_DAY answers
today (UTC), the AI tutor is not called again until tomorrow, so the free provider allowance can't be run dry and
the checked solver keeps working for everyone.

Only numbers are kept: no question, answer or visitor. The count lives in the running app's memory, so a restart
starts it again from zero (a restart is rare and only makes the safeguard more generous for that day).

Defaults: Groq's limits page lists 1,000 answers and 200,000 tokens a day for openai/gpt-oss-120b (19 Nov 2026). The token limit
was confirmed the same day, when Groq refused with "tokens per day (TPD): Limit 200000", counted over the last 24
hours. The defaults stay below both.
"""
from __future__ import annotations

from datetime import datetime, timezone
import threading

from .config import whole_number

DEFAULT_TOKENS_PER_DAY = 150_000
DEFAULT_ANSWERS_PER_DAY = 800


class DailyUsage:
    def __init__(self, today=lambda: datetime.now(timezone.utc).date()):
        self._today = today
        self._lock = threading.Lock()
        self._day = None
        self.tokens = 0
        self.answers = 0
        self.prompt_tokens = 0
        self.completion_tokens = 0

    def _roll(self):
        day = self._today()
        if day != self._day:
            self._day, self.tokens, self.answers, self.prompt_tokens, self.completion_tokens = day, 0, 0, 0, 0

    def allowed(self) -> bool:
        tokens = whole_number("AI_TOKENS_PER_DAY", DEFAULT_TOKENS_PER_DAY)
        answers = whole_number("AI_ANSWERS_PER_DAY", DEFAULT_ANSWERS_PER_DAY)
        with self._lock:
            self._roll()
            return self.tokens < tokens and self.answers < answers

    def record(self, prompt_tokens: int, completion_tokens: int) -> None:
        with self._lock:
            self._roll()
            self.answers += 1
            self.prompt_tokens += prompt_tokens
            self.completion_tokens += completion_tokens
            self.tokens += prompt_tokens + completion_tokens

    def report(self) -> str:
        with self._lock:
            self._roll()
            return (f"today: {self.answers} AI answers, {self.tokens} tokens "
                    f"({self.prompt_tokens} sent, {self.completion_tokens} written)")


TODAY = DailyUsage()
