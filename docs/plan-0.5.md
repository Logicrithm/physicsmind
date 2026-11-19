# PhysicsMind 0.5.0 — Learning through a conversation (plan)

Status: **agreed and built on `dev`** (19 Nov 2026), not released. The owner's decisions are at the end. Results,
limitations and token findings are in PROJECT_STATUS.md ("0.5.0 (on dev)").

## The problem

The live check of 0.4.0 (19 Nov 2026) showed that PhysicsMind cannot hold a conversation. Every message reaches the
AI tutor alone:

| Student said | PhysicsMind replied |
|---|---|
| "Can you explain that more simply?" (after kinetic energy) | "Which concept would you like a simpler explanation for?" |
| "Give me a question to try." (after acceleration) | A thrown-ball question, unrelated |
| "I think the answer is 5 m/s²." | "I'm not sure what problem you're working on." |
| "straight up" (after the solver asked which way the ball goes) | Would be read as a new question; today the student must retype everything |

The same check found teaching problems that are not about memory:

- a requested table was refused (the 0.4 rules say "No tables");
- terms such as "scalar", "vector" and "integrating" used without explanation;
- the kinetic energy "why" was empty ("comes from integrating the work") and, in one run, wrong ("the force
  needed grows with speed");
- idea answers sometimes end with a bold "Answer:" line copied from the calculation format.

0.5.0 fixes both: a student can keep talking to PhysicsMind about one topic, and the explanations teach better.

## What a student will be able to do

1. Ask a follow-up without repeating the question: "explain that more simply", "why?", "give me an example",
   "what's the difference between that and speed?".
2. Answer a clarifying question with just the missing piece ("straight up", "30°", "20 m/s") and get the
   **checked** answer.
3. Ask "give me a question on this" and get a question on the topic being discussed.
4. Send an attempt ("I think it's 5 m/s²") and have it checked against the question in play: by the solver when it
   can solve that question, otherwise by the AI, labelled as unchecked.
5. ~~Ask "what if it were thrown at 30 m/s?" after a solved problem and get a new **checked** answer.~~ Moved to
   0.6 by the owner's decision; in 0.5 such a question goes to the AI with the context and is labelled unchecked.
6. Ask for a format (a table, a list, shorter, more detail) and get it.

## How it works (design)

### Principle: the checked solver never sees the conversation, and the AI never overrules it

- The question reader and the solver keep working on **one complete problem text**, exactly as now. Conversation
  is used only to *build* that text (steps 2 and 5 below), deterministically, and the student is shown what was
  read ("I read this as: …"). So every checked number still comes from a problem the reader understood in full.
- When the AI sees an earlier checked answer, it sees it as a short, labelled summary ("Checked by PhysicsMind's
  solver: maximum height = 20.41 m"), and its instructions say never to change a checked result. A number the AI
  writes is still labelled "not independently verified".
- Unclear stays unclear: a merged problem that is still incomplete gets another clarifying question, never a guess.

### The order in which a message is handled (new)

1. **Too long** → refused (as now).
2. **Reply to a clarification**: the previous PhysicsMind turn was a clarifying question, and this message is short
   and asks nothing of its own (no "?", no question words, nothing the reader counts as an ask). The reader reads
   *original problem + reply*. Probe on 19 Nov 2026: 9 of 11 sample replies became solvable with the right numbers
   ("straight up" → 20.41 m, "30°" → 5.10 m, "from a 20 m cliff" → 2.02 s); the 2 others ("20 m", "down") stayed
   unclear and asked again, so no wrong number. A message that is a new question ("never mind, what is momentum?")
   is not merged.
3. **A change to the last solved problem** ("what if it were 30 m/s?", "and at 45°?"): the message holds exactly
   one quantity whose kind (speed, angle, height, g) appears once in the last solved problem. That quantity is
   replaced in the problem text, the reader reads the new text, and the student sees "I read this as: …". Anything
   less clear-cut goes to the AI tutor with the context, labelled unchecked. (This is the riskiest part; if testing
   shows misreadings, it is dropped from 0.5 rather than loosened.)
4. **A student's attempt** ("I think it's 5 m/s²", "I got 20 m", "is it 2 s?"): a number with a unit plus
   answer wording, and no new problem. The problem in play is the last problem in the conversation (the student's
   own question, or a practice question PhysicsMind gave).
   - If the reader can solve that problem: the attempt is compared with the checked result (unit-converted;
     right if it matches to the precision the student gave, within 1%). Reply: right, or "not quite", with an
     offer of a hint or the worked solution. The worked solution is the solver's own explanation.
   - Otherwise the AI checks it with the context, labelled unchecked.
5. **A complete new question** → reader first, exactly as now (solver / clarification / AI).
6. **Everything else** (explain simpler, why, example, give me a question, different topic) → AI tutor with the
   recent conversation.

Steps 2 to 4 are plain code: no AI call, so they cost nothing and are tested like the reader.

### What the AI sees

- The instructions (rewritten, see below), then **at most the last 3 exchanges**, then the new message.
- Earlier AI answers are cut to about 700 characters each; solver answers become a 1-2 line checked summary.
  History is capped at about 1,200 tokens.
- Measured on 19 Nov 2026 (real Groq calls): a question alone used **931 tokens**; a follow-up with 3 full earlier
  exchanges used **1,753**. Trimming should bring a follow-up to about 1,300. "Low reasoning effort" saved only about
  60 tokens, so it is not used.
- "New chat" clears the conversation. The instructions say: if the newest message is about something else, answer
  it on its own and ignore the earlier topic. No topic classifier is built; the evaluation tests topic changes.
- The conversation is built only from the visitor's own page session (Streamlit keeps one per visitor; the code
  has no shared caches or globals). A test runs two sessions side by side and checks that neither sees the other.

### Teaching quality: rewritten instructions

The 0.4 two-format rule fixed calculations (0 of 5 led with a result), so the calculation format stays. The rest
becomes guidance instead of a template:

- Work out what the student wants: an idea, a calculation, a comparison, a derivation, a check of their answer, a
  simpler version, a practice question.
- Explain every technical word in plain words the first time it is used ("a vector — a quantity with a direction,
  like 20 m/s north").
- Say *why* a formula works with a physical reason a school student can follow, not "it comes from integration".
- Match the detail to the question and to how the student writes; a "simpler" request gets fewer symbols and an
  everyday picture.
- Do what the student asks for, including tables and lists. Tables only when asked or when comparing things.
- No "Answer:" line on idea questions.
- When unsure, say so; never present uncertain physics as fact.
- Keep the instructions short: about 2,500 characters at most (now 1,890), since they are sent with every message.

Kinetic energy, the reference explanation the evaluation will check against: push an object from rest with a
steady force F. It speeds up evenly, so its average speed is v/2 and in time t it covers (v/2)·t. The work done is
force × distance = F·(v/2)·t, and F·t = m·v (a steady force adds m·v of momentum in time t), so the work is
½·m·v². The ½ comes from the *average* speed being half the final speed; v² because a faster object both needs
more push-time and covers more distance during it. A steady force is enough; the force does not "grow with speed".

### Safeguards

- **Token use is measured, not guessed:** every AI call logs its prompt and answer token counts (no text) to the
  server log; the evaluation reports totals.
- **Daily budget:** Groq's page lists 1,000 answers and **200,000 tokens a day** for this model; the per-minute
  figures match what the key itself reported (8,000 tokens a minute), but the daily token figure is **not
  confirmed** for the free plan (the page did not show which plan the table was for). If it applies, it is the
  real ceiling: about 150 follow-up answers a day for everyone together. Check: console.groq.com/settings/limits.
- **Rate limits:** a "too many tokens this minute" refusal that asks for a wait of 2 seconds or less is retried
  once; otherwise OpenRouter is tried, then a plain message. Checked answers, clarifications and attempts checked by
  the solver keep working without the AI.
- **Per-visit allowance:** stays at 10 AI answers unless you decide otherwise (see decisions). Steps 2-4 above
  don't use it.
- **Privacy:** the conversation is sent to the AI provider only as the questions already are, and is not saved.
  Feedback on a follow-up stores the follow-up plus the question it followed in the existing `question` field
  (limit 4,000 characters), so a rating can be understood later. **No database change.**
- **Existing behaviour:** a complete question is handled exactly as today. The 214 tests and the 140-question set
  must pass unchanged at every stage.

## Code changes (no rewrite)

| Part | Change |
|---|---|
| `physicsmind/conversation.py` (new) | Pure functions, no Streamlit: what the problem in play is, whether a message is a clarification reply / a change / an attempt, building the merged or changed problem text, building the trimmed history for the AI. |
| `physicsmind/answer.py` | `make_answer(question, history=…)` runs the order above; returns what was read so it can be shown. Without history it behaves exactly as now. |
| `physicsmind/tutor.py` | Accepts the history; new instructions; logs token use; one short retry on a per-minute limit. |
| `app.py` | Saves a little more with each reply (which problem it was about, the checked result); passes the history; feedback on follow-ups includes the earlier question. |
| `physicsmind/reader.py`, `projectile.py` | **Unchanged** (only read from). |
| Tests | New tests for every routing step, success and failure; the two-session isolation test; the old tests unchanged. |

Explanations are not yet split into separate steps, hints and examples: guided solving (0.6) needs that, 0.5 does
not, so it is not built early.

## Evaluation

1. **Conversations (offline, every test run):** 15 scripted conversations, about 60 turns. Each turn states who
   must answer (solver / clarification / AI / attempt check) and, for checked turns, the number. These run with a
   stand-in for the AI, so they are free and part of the normal tests.
2. **Conversations (real AI, run by hand):** the same 15 with the real AI; transcripts saved; each AI turn judged
   against a written rubric: correct physics, uses the context, clear, right level, follows the requested format,
   avoids the listed misconception. Judged by me reading every turn; a few automatic checks (maths draws, units,
   offer at the end) where they are reliable.
3. **20 concept questions** across mechanics, energy, gravity, waves, electricity, light and heat, at three
   levels. Each has key points and common misconceptions taken from standard school references (NCERT / OpenStax
   College Physics), written **before** the run. Same judging.
4. Before/after: the 0.4 readability report is re-run to check answers didn't grow long again.

The 15 conversations cover: a clarification answered with the missing piece; two clarifications in a row; a reply
that changes topic; "explain that more simply"; "I still don't get the difference between speed and acceleration";
"give me a question on this" then a right attempt; the same with a wrong attempt, then "hint", then "show me";
an attempt on a question the solver can't check; "what if it were 30 m/s?"; "what if" that is ambiguous; a table
request; a derivation then "why the ½?"; a misconception ("heavier things fall faster, right?"); a topic jump in
the middle; a long conversation that runs past 3 exchanges.

Honest limits: one judge (me) wrote both the rubric and the reader; a teacher or you should spot-check at least 5
transcripts. A good score here does not show general physics competence. A real-AI run uses about 80 answers
(about 120,000 tokens), so it is run when testers are not using the app, possibly over two days.

## Stages (each one tested before the next)

1. Clarification replies merged (no AI). Tests, eval 140/140.
2. Attempt checking against a solvable problem, with hint / worked-solution offers (no AI for the check).
3. AI sees the trimmed history; new instructions; token logging; retry. Offline conversation tests.
4. ~~"What if" changes to a solved problem~~: moved to 0.6.
5. Real-AI evaluation (15 conversations + 20 concepts), fixes, re-run.
6. App check on desktop and 375 px: every conversation type by hand. Docs, PROJECT_STATUS, about panel.
7. Ask you before commit and release. Then the live check and the student test.

Expected size: two or three sessions.

## Decisions for you

**Decided (19 Nov 2026):** 20 AI answers per visit for the supervised student test only (`AI_QUESTIONS_PER_VISIT`
in Secrets), with the token log and the shared daily safeguard; the production value stays 10 until real provider
limits and usage are confirmed. "What if" moves to 0.6. The five-student pilot goes ahead with no names, as an
initial experiment, not proof. The questions as they were asked:

1. **AI answers per visit:** a learning conversation of 15 messages would hit today's limit of 10. Suggested: 20
   during the student test, back to 10 if the daily budget runs out. (Steps 2-4 don't count.)
2. **"What if" changes (stage 4):** include in 0.5 as planned, or move to 0.6 to keep 0.5 smaller.

## Not in 0.5 (later)

Explanations split into steps and hints, guided step-by-step solving and progressive reveal (0.6); generated
practice sets, difficulty adjustment, misunderstanding tracking (0.7); diagrams, simulations, progress (later).
