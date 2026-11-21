# Reviewed explanation notes (design, 19 Nov 2026)

Status: **built on dev, not released. Every note is a DRAFT written by the AI developer from NCERT and OpenStax.
No teacher has reviewed any note yet.** The app says "draft notes" until a teacher signs a note off (see "Review").

## Why

The 0.5 live evaluation (`evals/conversation-review-2026-11-19.md`) found that about one AI answer in three on
known trap questions still contained a wrong everyday comparison, even after several instruction changes:

| Concept | Wrong claim seen live |
|---|---|
| Motion | a car with its brakes on that has stopped "is still accelerating"; brakes "make the car start moving backward" |
| Energy | a heavy box given "the same push" gets "a lot more" kinetic energy; "a big truck needs more fuel" as a picture of kinetic energy |
| Heat | a block of iron "contains far less thermal energy (heat)" |
| Orbits | a slightly slower Moon "would spiral down and crash"; a ball on a string "would spiral inward" if you stopped pushing |
| Sound | sound fails to cross an "empty hallway" (a hallway is full of air) |
| Light | blue light scattered "about ten times" more than red (the sum gives 4.4) |
| Circuits | a battery "pushes a fixed amount of water (current)" |

General instructions ("check every comparison") lowered the rate but could not remove it, because the AI invents
a fresh comparison each time. So the fix moves from *telling the AI to be careful* to *giving it the facts and
the examples to use, and checking its answer for the known wrong claims*.

## What it is

1. **A small library of notes**, `physicsmind/data/notes.json`, one note per school concept (9 so far: acceleration,
   Newton's first and third laws, kinetic energy, heat and temperature, gravity and orbits, sound needing a medium, scattering
   and the blue sky, current/voltage/series circuits). Each note holds:
   - `facts`: short, school-level statements, each one checkable;
   - `examples`: everyday pictures that have been checked against the facts (the AI may use these or none);
   - `avoid`: the misconceptions and misleading pictures it must not use, in plain words;
   - `wrong_claims`: the same misconceptions written as narrow text patterns, each with the sentence of correction
     a student sees if the pattern turns up in an answer;
   - `triggers`: words in a question that mean this note is relevant;
   - `sources`: where the facts come from (NCERT chapter titles, OpenStax College Physics chapter titles);
   - `review`: `draft` until a teacher signs it off with their role (no names needed) and the date.
2. **Grounding.** When a question (or, for a follow-up, the conversation it follows) matches a note, at most two
   notes are added to the AI's instructions as "PhysicsMind's notes". The AI is told to keep every claim
   consistent with them, to use only their examples or none, and to say in one short sentence when part of the
   question goes beyond them. Questions no note covers are answered as before.
3. **Checking the answer.** Every AI answer is searched for the `wrong_claims` of *all* notes (not only the ones
   that were sent), and for wording that presents the answer as checked ("verified by PhysicsMind", a forged
   "✅ checked result" line). If one is found:
   - the AI is asked once more, with the wrong sentence and its correction added to its instructions;
   - if the new answer is clean, the student sees only that one;
   - if it still says it (or the AI is unavailable), the student sees the answer with a correction line under it
     taken from the note: "⚠️ PhysicsMind's notes: the reply above says … That's not right: …".
   A forged checked-result line is always removed by code.
4. **Labels.** The caption under every AI answer still says "not independently verified", and now also names the
   notes used ("guided by PhysicsMind's draft notes on orbits") or says none covered the question. Checked solver
   results stay separate and are the only ones labelled "checked".

## What this does and does not guarantee

- It reliably removes the **known** wrong claims, in the wordings the patterns cover. A new wording of the same
  misconception, or a new misconception, still gets through. Each new one found should become a pattern and a test.
- It does not make an AI answer "checked". Only the solver's results are checked.
- The notes are only as good as their review. Until a teacher has read them, they are drafts by the developer.
- Cost: one note adds about 280 to 580 tokens to an answer (1,100 to 2,300 characters; at most two notes), while
  the general instructions lost about 70 tokens (the heat and orbit sentences moved into the notes). A second try
  (only when a wrong claim is found) costs one more answer.

## Review (how a teacher signs a note off)

`python -m physicsmind.notes --sheet docs/explanation-notes-review.md` writes a review sheet: every fact, example and
correction of every note with a tick box. A teacher marks each one right or wrong and notes changes. After the
changes are made, the note's `review` becomes `{"status": "reviewed", "by": "<role, e.g. class 11 physics teacher>",
"date": "..."}` and the label in the app changes from "draft notes" to "teacher-reviewed notes". A test keeps the
sheet in step with the notes.

## Adding a note

Add it to `notes.json` with facts, examples, avoid, triggers and sources; add at least one `wrong_claims` pattern
for each misconception seen live, with the exact live sentence as a test in `tests/test_notes.py`; run the pattern
over every saved transcript (`python -m physicsmind.notes --scan evals/*.md`) to see it flags nothing correct.

## Live result (21 Nov 2026)

`evals/conversation-review-2026-11-21.md`: the errors the notes were written for did not come back in 36
trap-question answers, but new, mostly milder mistakes appeared at about the same overall rate (about one answer in
seven), mostly about orbits. So notes and checks remove known errors; they don't make AI explanations dependable.
The open question is whether, for the most common school concepts, students should be shown the reviewed
explanation itself instead of an AI answer guided by it.
