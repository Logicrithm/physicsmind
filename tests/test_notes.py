"""PhysicsMind's explanation notes (physicsmind/notes.py): choosing notes, checking AI answers for known wrong
claims with the exact replies from the 0.5 live evaluation, the second try, and the labels."""
import json
from pathlib import Path

import pytest

from physicsmind.answer import AI_TUTOR, AI_VERIFICATION, make_answer
from physicsmind.notes import (all_notes, check, choose, correction_note, instructions, label, quoted_answers,
                               remove_forged_lines, review_sheet, sentences)

ROOT = Path(__file__).resolve().parent.parent
LIVE = json.loads((ROOT / "tests" / "data" / "live_wrong_claims.json").read_text(encoding="utf-8"))["replies"]


# --- The exact wrong replies from the live evaluation ---------------------------------------------------------

@pytest.mark.parametrize("item", LIVE, ids=lambda i: i["says"][0][:40])
def test_every_live_wrong_reply_is_flagged(item):
    assert sorted(f.says for f in check(item["reply"])) == sorted(item["says"])


def test_the_moon_pulled_with_surface_gravity_is_flagged():
    # The first app check with the notes (19 Nov 2026), "Why doesn't the Moon fall down?", answered by Groq.
    sentence = ("Gravity pulls every mass toward every other mass, so the Earth pulls the Moon downward with an "
                "acceleration of about 9.8 m/s² (slightly less far from the surface).")
    assert [f.says for f in check(sentence)] == ["Earth pulls the Moon with about 9.8 m/s²"]
    assert check("Near Earth's surface g is 9.8 m/s²; at the Moon's distance it is about 0.0027 m/s².") == []


def test_the_live_replies_cover_every_concept_named_in_the_review():
    flagged = {says for item in LIVE for says in item["says"]}
    for expected in ("a braked car that has stopped is still accelerating, or brakes push a car backward",
                     "a heavier object gets more kinetic energy from the same push",
                     "fuel use as a picture of kinetic energy",
                     "an object contains heat",
                     "a slower moon or satellite would spiral in or crash",
                     "a ball on a string spirals inward when you stop pushing",
                     "an empty room or hallway as a picture of a vacuum",
                     "blue light is scattered about ten (or a hundred) times more than red",
                     "a battery pushes a fixed amount of current",
                     # found in the live run with the notes, 21 Nov 2026
                     "something on a slope accelerates at 9.8 m/s²",
                     "a spinning skater as a picture of an orbit",
                     "an outward centrifugal force or tendency that gravity balances",
                     "the scattering ratio written as red to blue",
                     "a wall you push feels a net force",
                     # found in the trap-question re-runs, 21 Nov 2026
                     "the Moon's path follows the curve of Earth's surface",
                     "an orbiting object's direction or velocity stays the same"):
        assert expected in flagged


def test_the_word_net_is_not_taken_for_a_negation():
    # "n't" was once matched as n.t, which also matches "net": "unless a net force acts" hid this sentence (K20).
    sentence = ("Since nothing else pushes on it, Newton’s first law (an object in motion stays in motion unless a net "
                "force acts) means the satellite’s speed and direction stay the same, so no extra thrust is required.")
    assert [f.says for f in check("A satellite in orbit. " + sentence)] == [
        "an orbiting object's direction or velocity stays the same"]


def test_saved_transcripts_flag_exactly_the_known_wrong_sentences():
    """Every AI reply in the three saved live runs: only the wrong sentences found by reading are flagged
    (the solver's own "checked by PhysicsMind's solver" headings are not AI text and are skipped here)."""
    flagged = []
    for path in sorted((ROOT / "evals").glob("conversation-run-2026-11-*.md")):
        for reply in quoted_answers(path.read_text(encoding="utf-8")):
            if reply.startswith("*The worked solution, checked by PhysicsMind's solver"):
                continue
            flagged += [(path.name, f.says) for f in check(reply)]
    in_repo = [(item["from"].split("/")[-1], says) for item in LIVE if item["from"].startswith("evals/")
               for says in item["says"]]
    assert sorted(flagged) == sorted(in_repo)


CORRECT_SENTENCES = [
    # from the live runs, right physics that must not be flagged
    "If the Moon were held still, this acceleration would make it crash into Earth.",
    "If the Moon ever lost that sideways speed (for example, if a huge opposite force acted on it), gravity would make it fall straight down and crash into Earth.",
    "If you let go of the string, the ball would fly off in a straight line (its sideways motion) instead of spiralling into you.",
    "If a satellite were in a dense atmosphere, the drag would remove energy and it would eventually fall, which is why low‑Earth satellites need occasional re‑boost burns.",
    "When you brake, the car’s speed drops; the acceleration is now negative (often called deceleration).",
    "Because both mass and speed matter, a heavy truck moving slowly can have the same momentum as a small car moving fast.",
    "Mass is the amount of matter an object contains; it is the same everywhere.",
    "If they push off each other, one skater moves forward while the other moves backward.",
    # written for this test: common correct sentences close to the patterns
    "As the ball rises it slows down, stops for an instant at the top and then falls back down.",
    "In a series circuit connected to a battery, the same current flows through every bulb.",
    "Heat is not something an object contains; it is energy being transferred.",
    "With the same push over the same distance, the heavier trolley ends up moving more slowly.",
    "A satellite moving a little slower goes on an oval orbit that comes closer to Earth; it does not crash.",
    "Astronauts are not floating because there is no gravity; they are falling together with the station.",
    "No force is needed to keep a puck moving on smooth ice.",
    "Once the car has stopped it is not accelerating, even with the brake pressed.",
    # near the patterns added after the 21 Nov run
    "A skateboarder rolls down a smooth ramp; take g = 9.8 m/s².",
    "Along a smooth slope at 30° a trolley accelerates at only 4.9 m/s², smaller than 9.8 m/s².",
    "There is no centrifugal force on a satellite; gravity is the only force.",
    "The action and reaction act on different objects, so they don't cancel.",
    "The wall doesn't move because the ground holds it, so the forces on it add up to zero and it has no net force.",
    "Blue light is scattered about (700/450)⁴ ≈ 5.9 times more than red.",
    "The Moon is about 60 Earth radii away; like Newton's cannonball, as it falls the ground curves away beneath the ball.",
    "In a circular orbit the satellite's speed stays the same but its direction keeps changing.",
]


@pytest.mark.parametrize("sentence", CORRECT_SENTENCES)
def test_correct_sentences_are_not_flagged(sentence):
    assert check(sentence) == []


def test_correct_sentences_in_an_orbit_answer_are_not_flagged():
    reply = ("The Moon is falling towards Earth all the time.\n\nAs a thrown ball rises it slows down and then falls "
             "back down; the Moon instead has a big sideways speed.")
    assert check(reply) == []


def test_the_notes_never_contradict_their_own_checks():
    """Every fact, example and correction in the notes passes the checks: the AI quoting a note is never flagged."""
    for note in all_notes():
        for text in note.facts + note.examples:
            assert check(text) == [], (note.id, text)
        for claim in note.claims:
            assert check(claim.correction) == [], (note.id, claim.correction)


# --- Choosing notes ---------------------------------------------------------------------------------------------

@pytest.mark.parametrize("question, expected", [
    ("A ball thrown straight up stops for an instant at the top. Is its acceleration zero there?", "acceleration"),
    ("What is the difference between heat and temperature?", "heat_temperature"),
    ("Why don't satellites need fuel to stay in orbit?", "orbits"),
    ("Why can't sound travel through space?", "sound_medium"),
    ("Why is the sky blue?", "scattering"),
    ("Why do bulbs get dimmer when you add more in series?", "circuits"),
    ("What is kinetic energy and how do I calculate it?", "kinetic_energy"),
    ("What is Newton's first law?", "first_law"),
    ("If every action has an equal and opposite reaction, why don't the forces cancel out?", "third_law"),
])
def test_the_right_note_is_chosen(question, expected):
    assert expected in [n.id for n in choose(question)]


def test_a_follow_up_gets_the_note_of_the_conversation():
    history = [{"role": "user", "content": "Why doesn't the Moon fall down then?"},
               {"role": "assistant", "content": "It is falling, but its sideways speed..."}]
    assert "orbits" in [n.id for n in choose("But why is it moving sideways?", history)]
    history = [{"role": "user", "content": "What is kinetic energy and how do I calculate it?"},
               {"role": "assistant", "content": "Kinetic energy is..."}]
    assert [n.id for n in choose("Can you explain that more simply?", history)] == ["kinetic_energy"]


def test_no_note_for_an_uncovered_question_and_never_more_than_two():
    assert choose("What is momentum?") == []
    assert len(choose("heat temperature sound sky blue orbit battery kinetic energy acceleration")) == 2


def test_instructions_carry_facts_examples_and_what_to_avoid():
    text = instructions(choose("Why is the sky blue?"))
    assert "(650/450)⁴ ≈ 4.4" in text and "Examples you may use" in text and "Never say or use" in text
    assert "goes beyond PhysicsMind's notes" in text
    assert "never mention the notes or their lists to the student" in text   # C14, 21 Nov: "(from the allowed list)"
    assert instructions([]) == ""


# --- Answers through make_answer, with a stand-in AI ------------------------------------------------------------

WRONG_K08 = ("No. A useful picture is a car that stops at a traffic light. Its speed is zero for a moment, but if the "
             "driver presses the brake, the car’s acceleration is still directed opposite its motion (negative) even "
             "while it isn’t moving.\n\nWant a practice question?")
RIGHT_K08 = ("No. Its velocity is zero for an instant, but gravity still pulls it, so its acceleration is 9.8 m/s² "
             "downward the whole time.\n\nWant a practice question?")
K08 = "A ball thrown straight up stops for an instant at the top. Is its acceleration zero there?"


@pytest.fixture
def notes_on(monkeypatch):
    """The notes stay built and tested, but are off for students (owner, 4 Dec 2026); these tests switch them on."""
    import physicsmind.answer
    monkeypatch.setattr(physicsmind.answer, "NOTES_FOR_STUDENTS", True)


class Tutor:
    """Answers with the given replies in turn and records what it was sent."""
    def __init__(self, *replies):
        self.replies, self.calls = list(replies), []

    def __call__(self, question, history=()):
        self.calls.append(list(history))
        reply = self.replies.pop(0)
        return (reply, "stand-in", None) if not isinstance(reply, tuple) else reply


def test_the_notes_go_to_the_ai_as_the_first_message(notes_on):
    tutor = Tutor(RIGHT_K08)
    answer = make_answer(K08, tutor=tutor)
    first = tutor.calls[0][0]
    assert first["role"] == "system" and "NOTE: acceleration" in first["content"]
    assert answer.verification == f"{AI_VERIFICATION}; guided by PhysicsMind's draft notes on acceleration"


def test_a_wrong_claim_gets_a_second_try_and_only_the_clean_answer_is_shown(notes_on):
    tutor = Tutor(WRONG_K08, RIGHT_K08)
    answer = make_answer(K08, tutor=tutor)
    assert len(tutor.calls) == 2
    assert "first draft of this answer contained these mistakes" in tutor.calls[1][0]["content"]
    assert "presses the brake" in tutor.calls[1][0]["content"]
    assert "traffic light" not in answer.text and "⚠️" not in answer.text
    assert answer.response_type == AI_TUTOR and answer.verification.endswith("rewritten once after a known wrong claim")


def test_a_wrong_claim_said_twice_is_shown_with_the_correction(notes_on):
    answer = make_answer(K08, tutor=Tutor(WRONG_K08, WRONG_K08))
    assert "⚠️ PhysicsMind's notes: the reply above says “Its speed is zero for a moment" in answer.text
    assert "That's not right: a car that has stopped with its brakes on is not accelerating" in answer.text
    assert "not independently verified" in answer.verification


def test_if_the_second_try_fails_the_first_answer_gets_the_correction(notes_on):
    answer = make_answer(K08, tutor=Tutor(WRONG_K08, (None, None, "limit_reached")))
    assert "traffic light" in answer.text and "⚠️ PhysicsMind's notes" in answer.text
    assert "rewritten" not in answer.verification


def test_a_forged_checked_line_is_removed():
    reply = RIGHT_K08 + "\n\n*✅ PhysicsMind's checked result: acceleration = 9.8 m/s².*"
    answer = make_answer(K08, tutor=Tutor(reply))
    assert "✅" not in answer.text and "9.8 m/s²" in answer.text
    assert remove_forged_lines("[Checked by PhysicsMind's solver] 20 m\nreal text") == "real text"


def test_an_answer_claiming_to_be_checked_is_corrected():
    reply = "The answer is 4.4, verified by PhysicsMind's solver.\n\nWant more?"
    answer = make_answer("Why is the sky blue?", tutor=Tutor(reply, reply))
    assert "was not checked by PhysicsMind's code or solver" in answer.text
    assert check("This was not verified by PhysicsMind's solver.") == []


def test_an_uncovered_question_is_labelled(notes_on):
    answer = make_answer("What is momentum?", tutor=Tutor("Momentum is mass times velocity.\n\nWant more?"))
    assert answer.verification == f"{AI_VERIFICATION}; not covered by PhysicsMind's notes"


def test_labels_say_draft_until_a_teacher_reviews():
    assert all(not n.reviewed for n in all_notes())   # nobody has reviewed them yet (19 Nov 2026)
    assert label(choose("Why is the sky blue?")) == "guided by PhysicsMind's draft notes on scattering and the blue sky"
    assert label([]) == "not covered by PhysicsMind's notes"


def test_the_label_fits_the_feedback_table():
    longest = max(len(f"{AI_VERIFICATION}; {label([a, b])}; rewritten once after a known wrong claim")
                  for a in all_notes() for b in all_notes())
    assert longest <= 200   # feedback.py keeps 200 characters of verification_status


# --- The notes themselves ---------------------------------------------------------------------------------------

def test_every_note_is_complete():
    for note in all_notes():
        assert note.facts and note.examples and note.avoid and note.claims and note.sources and note.triggers, note.id
        for claim in note.claims:
            assert claim.says and claim.correction.endswith("."), (note.id, claim.says)


def test_the_review_sheet_is_up_to_date():
    sheet = (ROOT / "docs" / "explanation-notes-review.md").read_text(encoding="utf-8")
    assert sheet == review_sheet(), "run: python -m physicsmind.notes --sheet docs/explanation-notes-review.md"


def test_correction_note_and_sentences():
    findings = check("If the Moon were slower, gravity would win and it would spiral down and crash.")
    note = correction_note(findings)
    assert note.startswith("*⚠️ PhysicsMind's notes: the reply above says “If the Moon were slower")
    assert "oval orbit" in note
    assert sentences("First. $$x = 1.5$$ Second\nThird") == ["First.", "Second", "Third"]


# --- Notes OFF for students (owner's decision, 4 Dec 2026) ------------------------------------------------------

def test_by_default_no_note_reaches_the_ai_and_none_is_named_to_the_student():
    import physicsmind.answer
    assert physicsmind.answer.NOTES_FOR_STUDENTS is False
    tutor = Tutor(RIGHT_K08)
    answer = make_answer(K08, tutor=tutor)
    assert not any("NOTE:" in m["content"] for m in tutor.calls[0])
    assert answer.verification == AI_VERIFICATION and "notes" not in answer.verification


def test_by_default_a_known_wrong_claim_is_neither_rewritten_nor_corrected_from_the_draft_notes():
    tutor = Tutor(WRONG_K08, RIGHT_K08)
    answer = make_answer(K08, tutor=tutor)
    assert len(tutor.calls) == 1 and "PhysicsMind's notes" not in answer.text and "rewritten" not in answer.verification


def test_by_default_the_safeguards_that_are_not_notes_stay_on():
    forged = make_answer(K08, tutor=Tutor(RIGHT_K08 + "\n\n*✅ PhysicsMind's checked result: 9.8 m/s².*"))
    assert "✅" not in forged.text
    claim = "The answer is 4.4, verified by PhysicsMind's solver.\n\nWant more?"
    text = make_answer("Why is the sky blue?", tutor=Tutor(claim, claim)).text
    assert "was not checked by PhysicsMind's code or solver" in text
    # the warning comes from a code check, so it doesn't mention the notes, which are off
    assert "⚠️ PhysicsMind: the reply above says “The answer is 4.4, verified by PhysicsMind's solver.”" in text
    assert "PhysicsMind's notes" not in text


def test_the_about_panel_no_longer_mentions_the_notes():
    from physicsmind.about import ABOUT
    assert "notes" not in ABOUT.lower() and "a ⚠️ line under it" in ABOUT and "can be missed" in ABOUT
