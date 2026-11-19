# PhysicsMind — Chat-first Phase 1

A friendly, chat-style physics learning prototype for Windows.

## Included
- Chat-first Streamlit interface with colourful, student-friendly styling.
- Quick starter questions and session chat history.
- Checked answers for a launched object: maximum height, time to reach the top, time of flight and horizontal
  range, alone or together; straight up, at an angle or horizontally from a height. A question reader converts
  units (km/h, cm/s, degrees, radians...), works out what each number means, checks the formulas apply, and each
  answer is worked out two ways (SymPy and a direct formula) that must agree.
  When a question is unclear it asks instead of guessing, and the student can reply with just the missing piece.
- Conversation (0.5): a student's answer to a problem the solver can solve is checked by code; hints follow the
  solver's method without giving the answer; "show me the solution" gives the checked working. The AI tutor sees
  the last few messages, so follow-ups such as "explain that more simply" or "give me a question to try" work.
  A practice question it sets is read by the checked solver when it can be, so the student's answer to it is checked
  by code. Plain sums in an AI answer ("(650/450)⁴ ≈ 10") are worked out by code and a wrong one is pointed out.
- Optional free AI tutor for general physics questions: Groq first, OpenRouter as the second choice, with a
  per-visit allowance so the free daily answers last. It is labelled unchecked.
- Feedback after each answer, saved with the part that answered and the app version: in SQLite on this
  computer, or in a Supabase table when the app is online.
- No local GPU or local LLM required.

## Setup (Windows PowerShell)

```powershell
py --version
py -3.11 -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
streamlit run app.py
```

If PowerShell blocks activation:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\\.venv\\Scripts\\Activate.ps1
```

## Enable AI chat (optional)
1. Create a free key at https://console.groq.com/keys (about 1,000 answers a day) and/or
   https://openrouter.ai/keys (50 a day).
2. Copy `.env.example` to `.env` and add the key(s) after `GROQ_API_KEY=` / `OPENROUTER_API_KEY=`.
   Only keys in this folder's `.env` are used: a key set in Windows for another project is
   deliberately ignored.
3. Restart Streamlit.

No paid fallback is configured. Free-model availability and quotas can change.

## Evaluation set
`evals/questions.json` holds 100 questions with independently worked expected outcomes: 30 straightforward, 30 with
other units and angles, 20 ambiguous or incomplete (must get no number), 20 outside the solver (must go to the AI).

```powershell
python -m evals.run_eval
```

Results are correct, safe miss (no wrong number, but asked or passed to the AI needlessly) or dangerous (a wrong or
unwanted number; must be zero). The first, blind run scored 96 with 2 dangerous (`evals/first-run-2026-11-15.md`);
after fixing the reader it scores 100 (`evals/latest.md`). Since the set has now been fixed against, new questions
written by someone else are the real test. `tests/test_eval.py` stops any change that lowers the score.

## Put it online
See [DEPLOY.md](DEPLOY.md): Streamlit Community Cloud for the app, Supabase for feedback, `main` = live,
`dev` = work in progress.

## Run the tests
```powershell
pip install -r requirements-dev.txt
python -m pytest -q
```

## Current limitations
- General chat requires a free AI key. Each visit may ask `AI_QUESTIONS_PER_VISIT` AI questions (default 10);
  reloading the page starts a new visit, so this slows heavy use rather than stopping it.
- The checked solver answers only projectile questions about one object in free flight that lands on the ground:
  maximum height, time to the top, time of flight and range. Throws downward, drops, landing on a roof or table,
  and every other topic go to the AI tutor and are labelled unchecked.
- Other numerical problems are not yet automatically parsed into solver inputs.
- AI answers are asked to be short and plain (`physicsmind/tutor.py`), but they are not checked and vary from run to
  run. `python -m evals.readability` measures them (it uses about 10 real AI answers, so it is run by hand).
- The AI sees only the last 3 exchanges, cut short, and none when a complete new question starts a new topic.
  The whole app has a daily AI allowance (`AI_TOKENS_PER_DAY`, `AI_ANSWERS_PER_DAY`; see DEPLOY.md).
  `python -m evals.converse --offline` checks who answers each turn of 15 scripted conversations (free, part of
  the tests); `--live` runs them and 20 concept questions with the real AI for reading by hand. What reading the
  live runs found is in `evals/conversation-review-2026-11-19.md`: instructions reduce the AI's mistakes but do not
  remove them (for example a wrong scattering ratio in every "Why is the sky blue?" answer).
- "What if it were 30 m/s?" after a checked answer is answered by the AI, unchecked (planned for 0.6).
- Feedback is stored locally and is not automatically used to train the model.
- The current solver is not a complete physics verification engine.

## Next milestone
0.6: guided step-by-step solving with hints, and "what if" changes to a checked problem. See PROJECT_STATUS.md
and docs/plan-0.5.md.
