# Reading the 0.5 live evaluations by hand (19 Nov 2026)

Every AI answer in both full runs was read for its physics, not its formatting. "Correct" below means the physics a
school student would take away is right; a well-formatted answer with a wrong claim is counted as wrong. The
automatic checks in `evals/converse.py` only see who answered, required words, broken maths and the closing offer.

- Run 1: `evals/conversation-run-2026-11-19.md` (the 0.5 code before these fixes).
- Run 2: `evals/conversation-run-2026-11-19-after-fixes.md` (after the code fixes and the first instruction changes).
- Targeted re-runs of the answers that had physics problems: see "Re-runs" at the end.

## What the program checked

| | Run 1 | Run 2 |
|---|---|---|
| Conversation turns answered by the right part | 33 of 38 | **38 of 38** |
| Turns with an automatic flag | 7 (5 wrong part, 2 false "no offer") | 0 |
| AI answers | 49 | 46 |
| Tokens (provider's count) | 59,348 | 59,288 |

Run 1's five wrong-part turns were all C07 and C08: the AI wrote its practice questions in LaTeX
("$15\ \text{m/s}$", "$35^\circ$"), the question reader could not read them, so the student's attempt, the hints and the
solution went to the AI, unchecked. In run 2 they were checked by code (C07 "✅ Right", C08 "❌ Not quite", two
hints, then the solver's 2.04 s).

## Problems found by reading, and what was done

| Where | Run | What was wrong | Fix | Run 2 / re-runs |
|---|---|---|---|---|
| C07, C08 | 1 | Practice questions in LaTeX: attempts not checkable | `conversation.plain_maths` turns simple LaTeX into plain text; instruction "numbers in plain text, no $" | Fixed: both checked by code |
| C11 | 1 | Requested table broken: each formula cell split over several lines | `answer.streamlit_math` keeps formulas inline inside table rows | Fixed: table renders |
| C04 | 1 | "m s$^{-1}$" left in the units | Units are tidied again after the maths conversion | Fixed |
| C01, C10 | 1 | Program flagged "no offer" because PhysicsMind's checked-result line comes last | The check ignores that line | Fixed |
| K08 | 1 | Analogy: brakes "will make the car start moving backward" | Instruction: an everyday example only if it truly works the same way | Fixed: ball rolling up a hill |
| K12 | 1 | Physics error: iron at 20 °C "contains far less thermal energy because its particles move more slowly" (same temperature means the same average particle energy; objects don't contain heat) | Self-check instruction; a sentence on heat vs temperature | Fixed: heat as energy transferred |
| K13 | 1 | Analogy: sound fails to cross an "empty hallway" (a hallway is full of air) | As K08 | Fixed: no false analogy |
| K15 | 1 | Number: blue scattered "roughly ten times" more than red; (650/450)⁴ = 4.4 | "Work out any ratio you state" | **Not fixed in run 2** ("about ten times" again); instruction strengthened to "show the sum" |
| K18 | 1 | Analogy: "the pump pushes a fixed amount of water (current)" (a battery fixes the voltage, not the current) | As K08 | Fixed: the analogy no longer claims a fixed current |
| K11 | 1 | Muddled sponge analogy | As K08 | Gone in run 2 |
| C09 | 2 | Explains 80 m as "multiplied 20 × 4 and then doubled it" (that gives 160 m; 20 × 4 alone is 80 m) | "A mistake you suggest must give exactly their number" | See re-runs |
| C15 | 2 | "If the Moon were slower it would spiral down and crash; faster, it would escape", and gravity "balanced" by a centripetal force | Orbit sentence in the instructions | See re-runs |
| K10 | 2 | Unit written "N m⁻²" | Tidied to N/m² in code | Fixed in code |

## Answers judged correct (run 2)

Conversations: C01 (why the speed is zero at the top; keeps 20.41 m), C03 (momentum, no ball problem leaked), C04 and
its simpler version (½ explained by average speed), C05 (speed vs acceleration, new wording), C06 (the AI checks
"5 m/s²" against its own question: 24 m/s and 96 m, correct, labelled unchecked), C10 (what-if 30 m/s: 45.9 m,
correct; the checked line still shows the original 20.41 m), C11 (table), C12 (derivation and the 2 in the bottom),
C13 (heavier things), C14 (first law; bus; electrical power with no leak from the bus topic).
Borderline: C15 "why is it moving sideways" leans on the giant-impact story and angular momentum, and its "simpler"
version uses a skater pulling in her arms, which is about a different effect. Not wrong, but not school level.

Concepts K01-K20: correct apart from K15 (above). Minor: K13 says space has "far fewer than the billions of molecules
in a litre of air" (a litre of air holds about 2.5 × 10²² molecules, so "billions" is a big understatement but the
point stands); K20 has one garbled sentence ("the curve of its straight-line path"). K19 calls a carbon resistor
non-ohmic in run 1 (they are made to be close to ohmic); not repeated in run 2.

## What this shows and what it doesn't

- Code fixes (practice-question reading, tables, units, the offer check) are deterministic and have tests with the
  exact texts from run 1.
- Instruction changes make errors less likely; they can't guarantee anything. K15 kept its wrong ratio after the
  first change, and run 2 produced two errors that run 1 didn't have (C09, C15). Every AI answer stays labelled
  "not independently verified", and a checked solver result is always shown separately.
- 20 concept questions and 15 conversations, read by one person (an AI), are a small sample.

## Re-runs

After run 2 the instructions gained "show the sum" for any "N times", "a mistake you suggest must give exactly their
number" and a sentence on orbits. The seven answers that had physics problems (C09, C15, K08, K12, K13, K15, K18)
were then run three more times each (36 AI answers, 51,160 tokens), because one good answer proves little.

| Item | Right in the 3 re-runs | Notes |
|---|---|---|
| C09 explaining "I got 80 m" | 3 of 3 | each suggested mistake gives 80 m (20 × 4, or 10 × 4 doubled) |
| C15 orbit | 3 of 3 | no "slower → crash"; "why sideways" still leans on the giant impact (borderline, not wrong) |
| K08 acceleration at the top | 2 of 3 | once again a braking car that "accelerates backward because the brakes … are still applying a force" |
| K12 heat and temperature | 3 of 3 | heat as energy transferred, never "contains heat" |
| K13 sound in space | 3 of 3 | one used an empty-stadium "wave", which is right |
| K15 sky blue | **0 of 3** | "(700/450)⁴ ≈ 10", "(650/450)⁴ ≈ 10", "10 times more than green and ~100 times more than red" (true: 5.9, 4.4, 2.2, 4.4) |
| K18 bulbs in series | 3 of 3 | the water analogy now keeps the pressure (voltage) fixed |

**K15 cannot be fixed by instructions.** The AI writes the right sum and a wrong result every time. So code now checks
the sums in every AI reply (`physicsmind/arithmetic.py`): a sum written with numbers only is worked out, and if the
AI's result is more than 20% out, a line under the reply says so ("(650/450)^4 is about 4.35, not 10. The rest of the
reply is not checked."). Over all 47 such sums in every AI answer from the five live runs and both readability runs,
it flagged exactly the 2 wrong ones and none of the 45 right ones. It can't catch a number given without its sum
("~100 times"), so the third K15 answer would still go out wrong.

## Final full run (`evals/conversation-run-2026-11-19-final.md`)

All 15 conversations and 20 concepts again, after every change above except the last two instruction edits and the
last two code fixes (both listed after the table). 49 AI answers, 66,482 tokens, all from Groq.

Right part answered **34 of 38**: in C08 the AI's practice question said "Assuming the only force acting after the
kick is gravity". The question reader treats any mention of a force as a second question (on purpose, so it never
gives a number for something it doesn't solve), so the attempt, the two hints and the solution went to the AI. They
were correct (2.04 s) and labelled unchecked, but not checked by code.

Read by hand, physics a student would take away wrongly:

| Where | What it said | Why it's wrong |
|---|---|---|
| C04 "explain more simply" | a heavy box given "the same push" gets "a lot more" kinetic energy | the same push over the same distance gives the same energy; a heavier box gets slower, not more energetic |
| K08 | a car stopped at a light with the brake pressed still has an acceleration | a stopped, braked car has zero acceleration |
| C15 "why is it moving sideways" | a ball on a string "would spiral inward and hit you" if you stopped pushing; a skater "keeps rotating unless she stretches out her arms" | the ball keeps circling without any push; a skater stretching her arms slows down but keeps rotating |

Loose but not wrong: C05 "the faster the force acts, the larger the acceleration"; C15/K20 describe the orbit as
speed "balancing" gravity; K16 compares refraction to "a car turning when it hits a patch of ice" (the usual picture
is a slower surface such as mud). Correct this time: K15 (no wrong ratio: "halving the wavelength makes the
scattering 16 times stronger"), C09, C11's table, C12, C13, and the rest of K01-K20.

Changes after the final run, each re-tested three times on the items it targets (not on the whole set):

1. **Practice questions written like a textbook question** (no words about forces or energy unless asked), plus code
   that reads a practice question spread over several paragraphs and strips "\( \)" maths. C06-C08 three times:
   right part answered 10 of 10, 10 of 10 and 6 of 10. The 6 of 10 was the question split over paragraphs, fixed
   in code and then 10 of 10 three more times. Tested with the exact texts.
2. **"Simpler" no longer asks for an everyday picture every time**, and the comparison rule names the braked-car
   case. C04, C15, K08, K16 three times. C04 "simpler" was right 2 of 3 (the third compared kinetic energy to a
   truck needing more fuel, misleading). C15 was right 2 of 3 (once again "if its speed were slower, it would spiral
   inward"). K08 had a car with "the engine's brakes" pulling it downhill once in 3. K16 was right 3 of 3 (now "a
   smooth road onto a muddy one").

**Conclusion.** Code fixes are reliable and tested. Instruction changes lower the rate of wrong comparisons but
don't remove them: in the last re-runs about one answer in three on these known trap questions still had a wrong or
misleading comparison. A school student can't tell which one, so every AI answer stays labelled "not independently
verified", checked solver results are always shown separately, and the student pilot should ask testers to flag
any explanation that seems off. A lasting fix needs a different approach (reviewed explanations for the common
school questions, or a second check of each AI answer), which is a decision for a later milestone.

## Token use measured on 19 Nov 2026

15 live runs, 240 AI answers, 321,016 tokens (237,496 sent, 83,520 written) as counted by Groq; 1,338 tokens per
answer on average. The instructions now cost about 950 tokens per answer: 3,816 characters, up from 2,962 at the
start of 0.5. Groq never refused, and today's total passed 200,000 tokens around the middle of the final run. (This conclusion was wrong; see the correction below.) So the
"200,000 tokens a day" figure on Groq's limits page does not appear to apply to this free account, or is counted
differently. The 1,000 answers a day and 8,000 tokens a minute still apply. During the app check one question went to OpenRouter
instead. The local log didn't show why; most likely Groq's per-minute limit right after a test run, since Groq
answered normally a minute later. The backup answer was correct and labelled.

**Correction (later on 19 Nov 2026):** Groq did refuse once the account reached its limit: "tokens per day (TPD): Limit 200000 … Please try again in 12m45s". So the 200,000-token daily limit does apply, counted over the last 24 hours rather than per calendar day. Why 321,016 tokens went through first isn't confirmed; most likely Groq doesn't count repeated (cached) instruction tokens towards the limit.
