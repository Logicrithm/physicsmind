# Reading the live evaluation with explanation notes by hand (21 Nov 2026)

Every AI answer was read for its physics, not its formatting. All runs used Groq only (`--groq-only`), so no answer
came from the backup model.

| Run | File | AI answers | Tokens |
|---|---|---|---|
| Full: 15 conversations, 20 concepts | `conversation-run-2026-11-21-notes.md` | 46 (+1 rewrite) | 79,273 |
| Trap questions, re-run 1 (after the first fixes) | `conversation-run-2026-11-21-traps-1.md` | 18 | 33,785 |
| Trap questions, re-run 2 | `conversation-run-2026-11-21-traps-2.md` | 18 (+1 rewrite) | 35,722 |

148,780 tokens for 84 AI calls: about 1,770 tokens per call (about 1,340 before the notes). Groq did not refuse.
The trap questions re-run: C04, C11, C14, C15, K02, K08, K12, K13, K15, K18, K20.

## What the program checked

- Right part answered: 38 of 38 turns in the full run; 11 of 11 in each re-run.
- In the full run, 29 of 46 AI answers were guided by a note and 17 had none. One answer was rewritten after a
  known wrong claim (C05), and no correction line was shown.
- In the re-runs, all 36 answers had a note. One was rewritten (C15 "why sideways"), and no correction line was
  shown.

## The known errors from 19 Nov: gone in these runs

None of the wrong claims found on 19 Nov came back in the 36 trap-question answers over the three runs:

- the braked car "accelerating" (K08);
- the heavy box getting "more energy" from the same push (C04);
- the slower Moon that "spirals and crashes" (C15);
- iron that "contains heat" (K12);
- the "empty hallway" (K13);
- "ten times" for the blue-sky ratio (K15);
- the battery giving a "fixed current" (K18).

The answers used the notes' checked examples instead (the shopping trolleys, the bicycle on a slope, the bell in a
jar, Newton's cannon). The Moon's pull came out right as 0.0027 m/s² in every run after it was added to the notes.

## New problems found by reading

| Where | Run | What it said | Kind | What was done |
|---|---|---|---|---|
| C06 | full | 🔢 line "9.8^2 × 0.5 is about 48, not 24" under a **correct** sum | **code bug**: the unit "m/s²" read as squaring | fixed in `arithmetic.py`; test with the exact reply |
| C11 | full | bicycle on a slope with acceleration "–9.8 m/s²" | wrong | slope fact (g sin θ) and a check; right in both re-runs |
| C14 | full | "Everyday illustration (from the allowed list)" | instructions leaked | "never mention the notes"; no leak in the re-runs |
| C15 | full | the Moon's motion explained by a spinning skater; the solar-nebula story | misleading | Moon's origin added to the notes, skater check; gone in the re-runs |
| K02 | full | "the wall feels a net force" | wrong | new note on Newton's third law, wall check; re-run 1 right, re-run 2 "the wall feels it too" (muddled) |
| K15 | full | "the ratio of scattered red to blue is 5.9" (it is blue to red) | slip | check; right in both re-runs |
| K20 | full | a "centrifugal tendency" that gravity "balances" | misleading | check; gone in the re-runs |
| K20 | re-run 1 | "the satellite's speed and direction stay the same" | wrong | check (added after the re-runs) |
| C15 | re-runs 1, 2 | "Earth's surface curves away beneath" the Moon (3 times) | misleading | check (added after the re-runs) |
| C15 | re-runs 1, 2 | practice question: will it orbit? (no planet radius given) | flawed question | not fixed; see limitations |
| K18 | re-run 2 | water picture: "less water (energy) passes" | muddled | not fixed |

While adding the last two checks, a bug in the checks themselves turned up. The exception meant for "n't" (as in
"doesn't") also matched the word "net", so any sentence with "a net force" was never checked. It is fixed, with a
test.

## Counting honestly

Over the 82 AI answers in the three runs:

- 4 stated something wrong: C11 slope, K02 wall, K15 ratio, K20 direction;
- 8 used a misleading picture or wording;
- 2 practice questions couldn't be answered with the data given.

So about one answer in seven had a problem, and one in twenty a wrong fact.

That is not clearly better than the final run of 19 Nov, where about 3 of 49 answers had a wrong comparison. The
notes removed every error they were written for. The AI then made **different** mistakes, mostly milder and
mostly on orbits (C15 alone had 6 of the 14). Each new one now has a check, but the next run will probably find
another.

## Checks against every saved reply

The 26 checks flag 40 sentences in the 355 saved AI replies from 19 and 21 Nov. All 40 were read:

- 26 state something wrong;
- 14 use a picture the notes forbid (the skater, the Moon skimming Earth's surface).

None of the 40 is a correct sentence flagged by mistake. One false alarm, a practice question that just stated
g = 9.8 m/s² for a ramp, was found and removed while writing the checks.

## Conclusion

The notes and checks work for what they cover: known errors are prevented, or corrected under the answer. They do
not make AI explanations dependable: on these trap questions new mistakes appear at a similar rate. A school
student still can't tell a muddled sentence from a right one. So AI answers must stay labelled unchecked. The
remaining choice is whether, for the most common school concepts, the student should get the reviewed
explanation itself rather than an AI answer guided by it.
