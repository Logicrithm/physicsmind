"""What PhysicsMind can do, shown to testers in the app. Keep it honest: update it with every release that changes
what the checked solver handles, and with the latest evaluation score (evals/latest.md)."""

TITLE = "ℹ️ What PhysicsMind can do, what's coming, and how you can help"

ABOUT = """
**✅ Checked answers (worked out by code and double-checked)**

- For a thrown or launched object: the **maximum height**, the **time to reach the top**, the **total time in the
  air** and the **horizontal range**, or several of these in one question.
- Straight up, at an angle, or horizontally from a height; from the ground or from a raised point such as a
  building or cliff, landing on the ground.
- Understands units and converts them: m/s, km/h, cm/s, mph, ft/s, km/s; degrees, radians and π/4; heights in m,
  cm or km; your own value of g (9.8, 9.81, 10, or the Moon's if you give it).
- Shows every step, the formula, and anything it assumed.
- **If your question is unclear or missing something, it asks you instead of guessing.** Just reply with the
  missing piece ("straight up", "at 30°", "20 m/s").
- **Try it yourself:** send your answer ("I got 20.4 m") and it is checked against the worked-out result. If it's
  not right, ask for a **hint** (it won't give the answer away) or **"show me the solution"**.
- Test score: **140 / 140** on our 140-question test set. On their first, blind tries it scored 96 / 100 on the
  first questions and 39 / 40 on the newer time-and-range ones; every miss was fixed.

**🤖 Everything else: the AI tutor (not checked)**

- Concepts, other topics and other kinds of problems are answered by an AI. It is usually helpful but **can be
  wrong**: its answers are labelled "not independently verified". Each visit gets a limited number of AI questions,
  shared fairly between everyone testing.
- It remembers the last few messages, so you can ask "explain that more simply", "why?", "give me a question to
  try" or "is my answer right?". Asking about something new starts a fresh topic; **New chat** clears everything.
- For some common school topics (acceleration, Newton's first and third laws, kinetic energy, heat, orbits, sound,
  the blue sky, circuits) the AI is given PhysicsMind's notes: checked facts and examples. The caption under the answer says
  which notes were used. They are **drafts until a teacher reviews them**.
- If an AI answer repeats a known mistake from those notes, it is rewritten; if it still says it, a ⚠️ line under
  the answer corrects it. If a plain sum works out differently (for example "(650/450)⁴ ≈ 10"), a line says so.
  Nothing else in an AI answer is checked.
- Its answers are kept short and in plain words. For a calculation it lists what is given, shows the steps, and
  gives the result at the end. If one is hard to read, choose "Hard to read / looks broken" below it.

**🛠️ Being worked on next**

- Step-by-step guided solving with hints, and "what if it were 30 m/s?" changes to a checked problem
- Throws downward and objects that are dropped
- Landing somewhere higher or lower than the ground (a roof, a table)
- Straight-line motion with constant acceleration
- Numbers written in words ("twenty")

**🙋 How you can help**

- Rate every answer with 👍 or 👎. A 👎 with a short note on what's wrong helps most.
- Try tricky wording, unusual units and real textbook questions. **A wrong checked answer is the most valuable
  thing you can find.**
- Tell us which questions you wish it could answer.
- Please don't include your name or other personal details.
"""
