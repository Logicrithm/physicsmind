# PhysicsMind student test (for 0.5.0)

**Question it answers:** after learning a topic with PhysicsMind, can a student solve a similar question on their
own, and where do they get confused?

Run it after 0.5.0 is live. About 30 minutes per student, 5 students, ideally school students (classes 9-12) or
first-year students who have not yet mastered the topics.

## Privacy

- No names, emails, schools or photos are written down. Each student is S1 to S5.
- Ask students not to type personal details into PhysicsMind (the app says so too).
- Your notes stay on your computer, not in the project folder or online.
- Their chat is not saved by PhysicsMind; only ratings they choose to send are saved, with no name.
- Feedback is read by you and me; it is never used to train an AI.

## Setup

- A phone or laptop with https://physicsmind.streamlit.app open on a **new chat**. If it shows "This app has gone
  to sleep", press the wake-up button a minute before the student starts.
- A sheet of paper and a calculator for the student. You watch and take notes; you don't help with the physics.

## Steps (per student)

1. **Before (3 min, paper, no PhysicsMind).** Give the two "before" questions. If they can already solve both,
   note it and pick a topic they don't know yet (the test measures learning, not what they knew).
2. **Learn topic A with PhysicsMind (8 min).** Say: *"Learn what acceleration is. Ask anything you want, as many
   times as you want, in your own words. Ask for a question to try if you like."*
3. **Learn topic B with PhysicsMind (8 min).** Say: *"Now learn how to work out how high a ball thrown straight up
   goes, and how long it takes to get there."*
4. **After (6 min, paper, no PhysicsMind).** Give the three "after" questions.
5. **Talk (5 min).** Ask the four questions at the end.
6. Ask them to rate any answers in the app if they want to (👍/👎 and the issue list).

## Questions

| | Question | Answer |
|---|---|---|
| Before A | A cyclist speeds up from 2 m/s to 8 m/s in 3 s. What is her acceleration? | 2 m/s² |
| Before B | A ball is thrown straight up at 15 m/s. How high does it go? (g = 9.8 m/s²) | 11.48 m |
| After A1 | A bus slows from 15 m/s to 5 m/s in 4 s. What is its acceleration? | −2.5 m/s² (slowing by 2.5 m/s every second) |
| After A2 | A car goes round a bend at a steady 40 km/h. Is it accelerating? Why? | Yes: its direction changes, so its velocity changes |
| After B | A stone is thrown straight up at 12 m/s. How long does it take to reach the top, and how high does it go? (g = 9.8 m/s²) | 1.22 s, 7.35 m |
| Extra (if time) | A football is kicked at 18 m/s at 40° above the horizontal. How far away does it land? (g = 9.8 m/s²) | 32.56 m |

The B answers were worked out by PhysicsMind's checked solver (19 Nov 2026); the A answers by hand.

## What to write down (one row per student)

| | S1 | S2 | S3 | S4 | S5 |
|---|---|---|---|---|---|
| Before A right? | | | | | |
| Before B right? | | | | | |
| After A1 right? | | | | | |
| After A2 right, with a reason? | | | | | |
| After B right (both parts)? | | | | | |
| Messages sent (count) | | | | | |
| Follow-ups used ("simpler", "why", "give me a question", answering a clarification, sending an attempt) | | | | | |
| Where they looked confused or stuck (what PhysicsMind said just before) | | | | | |
| Any answer that was wrong or misleading (copy the words) | | | | | |
| Did the app ever forget what they were talking about? | | | | | |
| Did it hit "You've used the AI-tutor questions for this visit"? | | | | | |

## Talk questions

1. Which explanation helped you most? Which one confused you?
2. Was there a moment you wanted to ask something but didn't know how?
3. When you tried a question, was the feedback useful?
4. What would you want PhysicsMind to do that it didn't?

## What counts as success

- At least 4 of 5 students get **After B** right, and at least 3 of 5 get **After A1** right, after getting the
  matching "before" question wrong or not knowing it.
- No wrong physics in any answer they saw (one wrong answer is a bug to fix before more testing).
- Follow-ups worked: the app never asked "which concept?" or "what problem?" when it should have known.

Five students show problems, not proof: a good result means "worth testing with more students", not "it works".

## Afterwards

Send me the filled table (no names) and export the feedback table as CSV to Downloads like last time. I will
group what they found into confusing explanations, wrong answers, missing features and usability, turn any bug into
a test, and suggest what to change before 0.6.
