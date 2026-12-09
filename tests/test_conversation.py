"""0.5.0: learning through a conversation. The AI is always replaced here; where a reply must come from code, the
stand-in AI fails the test if it is called."""
from pathlib import Path
from types import SimpleNamespace

import pytest
from streamlit.testing.v1 import AppTest

from physicsmind.answer import AI_TUTOR, AI_UNAVAILABLE, CLARIFICATION, SOLVER, make_answer
from physicsmind.conversation import (ATTEMPT_CHECK, HINT, feedback_question, history_for_ai, is_new_question,
                                      practice_question, student_attempt)
from physicsmind.tutor import DAILY_CAP, FAILED, PROVIDERS, ask_tutor
from physicsmind.usage import DailyUsage

APP = str(Path(__file__).resolve().parent.parent / "app.py")


class Tutor:
    """A stand-in AI that records what it was sent."""

    def __init__(self, reply="An explanation from the AI.", error=None):
        self.reply, self.error, self.calls = reply, error, []

    def __call__(self, question, history=()):
        self.calls.append((question, list(history)))
        return (None, None, self.error) if self.error else (self.reply, "test-model", None)


def no_ai(question, history=()):
    pytest.fail(f"the AI must not be called for: {question}")


class Chat:
    """A conversation the way app.py keeps it."""

    def __init__(self, tutor=no_ai):
        self.messages, self.tutor = [], tutor

    def say(self, text, tutor=None):
        answer = make_answer(text, tutor=tutor or self.tutor, history=list(self.messages))
        self.messages.append({"role": "user", "content": text})
        self.messages.append({"role": "assistant", "content": answer.text, "response_type": answer.response_type,
                              "problem": answer.problem, "summary": answer.summary, "ask": answer.ask})
        return answer


# --- Stage 1: replying to a clarifying question ---

def test_answering_a_clarifying_question_with_just_the_missing_piece_gets_the_checked_answer():
    chat = Chat()
    assert chat.say("A ball is thrown at 20 m/s. Find its maximum height.").response_type == CLARIFICATION
    answer = chat.say("straight up")
    assert answer.response_type == SOLVER and "**Answer: 20.41 m**" in answer.text
    assert "*I read this as:* A ball is thrown at 20 m/s. Find its maximum height. straight up" in answer.text


@pytest.mark.parametrize("reply, expected", [("at 30 degrees", "5.10 m"), ("30°", "5.10 m"),
                                             ("It is thrown vertically upward.", "20.41 m")])
def test_other_ways_of_giving_the_missing_direction(reply, expected):
    chat = Chat()
    chat.say("A ball is thrown at 20 m/s. Find its maximum height.")
    answer = chat.say(reply)
    assert answer.response_type == SOLVER and expected in answer.text


def test_two_clarifications_in_a_row_keep_everything_given_so_far():
    chat = Chat()
    assert chat.say("A ball is thrown. Find its maximum height.").response_type == CLARIFICATION
    second = chat.say("20 m/s")
    assert second.response_type == CLARIFICATION and "20 m/s" in second.text
    answer = chat.say("straight up")
    assert answer.response_type == SOLVER and "20.41 m" in answer.text


def test_answering_down_gets_the_readers_honest_reply_and_no_number():
    # Thrown downward, it never rises: the reader says so (downward throws are not solved yet, on hold).
    chat = Chat()
    chat.say("A ball is thrown vertically at 15 m/s. Find the maximum height.")
    answer = chat.say("down")
    assert answer.response_type == CLARIFICATION and "downward" in answer.text and "11.48" not in answer.text
    assert "It is thrown downward." in answer.text   # shown in "I read this as"


def test_a_reply_that_is_still_not_enough_gets_another_clarifying_question():
    chat = Chat()
    chat.say("A ball is thrown. Find its maximum height.")
    answer = chat.say("upwards")
    assert answer.response_type == CLARIFICATION and "speed" in answer.text.lower()


def test_asking_for_a_practice_question_goes_to_the_ai_not_the_solver():
    tutor = Tutor("**Practice question:** A ball is thrown straight up at 15 m/s. How high does it go? Take g = 9.8 m/s².")
    for request in ("Give me a question to try on maximum height.", "Can you give me a practice problem?",
                    "Test me on projectiles", "Another one please"):
        assert Chat(tutor).say(request).response_type == AI_TUTOR, request


def test_a_new_question_after_a_clarifying_question_starts_a_new_topic():
    tutor = Tutor()
    chat = Chat(tutor)
    chat.say("A ball is thrown at 20 m/s. Find its maximum height.")
    answer = chat.say("Never mind, what is momentum?")
    assert answer.response_type == AI_TUTOR
    question, history = tutor.calls[-1]
    assert question == "Never mind, what is momentum?" and history == []   # the ball is not mixed in


def test_a_reply_that_adds_nothing_is_not_merged():
    tutor = Tutor("You're welcome! Which way is it thrown?")
    chat = Chat(tutor)
    chat.say("A ball is thrown at 20 m/s. Find its maximum height.")
    assert chat.say("thanks").response_type == AI_TUTOR


def test_a_complete_new_problem_after_a_clarifying_question_is_read_on_its_own():
    chat = Chat()
    chat.say("A ball is thrown at 20 m/s. Find its maximum height.")
    answer = chat.say("A stone is thrown straight up at 12 m/s. Find its maximum height.")
    assert answer.response_type == SOLVER and "7.35 m" in answer.text and "I read this as" not in answer.text


# --- Stage 2: the student's own attempts, hints and the worked solution, all from code ---

def solved_chat():
    chat = Chat()
    chat.say("A ball is thrown straight up at 20 m/s. Find its maximum height.")
    return chat


@pytest.mark.parametrize("attempt", ["I think it's 20.4 m", "I got 20.41 m", "20.4 m?", "my answer is 20 m",
                                     "is it 0.0204 km?"])
def test_a_right_attempt_is_confirmed_by_the_solver(attempt):
    answer = solved_chat().say(attempt)
    assert answer.response_type == ATTEMPT_CHECK and "✅ **Right.**" in answer.text


@pytest.mark.parametrize("attempt", ["I think it's 25 m", "I got 40.8 m", "is it 10 m?"])
def test_a_wrong_attempt_is_not_told_the_answer(attempt):
    answer = solved_chat().say(attempt)
    assert answer.response_type == ATTEMPT_CHECK and "❌ **Not quite.**" in answer.text
    assert "20.41" not in answer.text and "hint" in answer.text


def test_an_answer_of_the_wrong_kind_is_explained():
    answer = solved_chat().say("I think it's 2 s")
    assert "a time (in seconds)" in answer.text and "a length (in metres)" in answer.text


def test_hints_go_one_step_at_a_time_and_never_give_the_answer():
    chat = solved_chat()
    chat.say("I got 25 m")
    first, second, third = chat.say("hint"), chat.say("another hint please"), chat.say("hint")
    assert first.response_type == second.response_type == third.response_type == HINT
    assert "Hint 1" in first.text and "Hint 2" in second.text and "every hint I have" in third.text
    assert not any("20.41" in a.text for a in (first, second, third))


def test_the_worked_solution_comes_from_the_solver():
    chat = solved_chat()
    chat.say("I got 25 m")
    answer = chat.say("show me the solution")
    assert answer.response_type == SOLVER and "**Answer: 20.41 m**" in answer.text


def test_an_attempt_at_a_practice_question_from_the_ai_is_checked_by_the_solver():
    tutor = Tutor("Try this one.\n\n**Practice question:** A ball is thrown straight up at 15 m/s. How high does it go? "
                  "Take g = 9.8 m/s².\n\nWant a hint?")
    chat = Chat(tutor)
    chat.say("Give me a question to try on maximum height.")
    answer = chat.say("I got 11.5 m", tutor=no_ai)
    assert answer.response_type == ATTEMPT_CHECK and "✅" in answer.text
    assert chat.say("I got 12 m", tutor=no_ai).response_type == ATTEMPT_CHECK


def test_an_attempt_at_a_problem_the_solver_cannot_do_goes_to_the_ai_with_the_context_and_stays_unchecked():
    tutor = Tutor()
    chat = Chat(tutor)
    chat.say("A car slows from 20 m/s to rest in 4 s. How far does it travel while stopping?")
    answer = chat.say("I think the answer is 40 m")
    assert answer.response_type == AI_TUTOR and answer.verification.startswith("LLM response; not independently verified")
    assert tutor.calls[-1][1][0]["content"].startswith("A car slows")


def test_an_older_problem_is_not_used_after_the_topic_changed():
    tutor = Tutor()
    chat = solved_chat()
    chat.say("What is momentum?", tutor=tutor)
    answer = chat.say("I got 20.4 m", tutor=tutor)
    assert answer.response_type == AI_TUTOR   # not checked against the ball problem


# --- Stage 3: what the AI is shown ---

def test_explain_that_more_simply_sends_the_earlier_explanation():
    tutor = Tutor("Kinetic energy is the energy something has because it moves.")
    chat = Chat(tutor)
    chat.say("What is kinetic energy?")
    chat.say("Can you explain that more simply?")
    question, history = tutor.calls[-1]
    # the conversation only: PhysicsMind's notes are off for students (owner, 4 Dec 2026)
    assert [m["role"] for m in history] == ["user", "assistant"]
    assert history[0]["content"] == "What is kinetic energy?"


def test_a_checked_result_reaches_the_ai_as_a_labelled_summary_and_stays_under_the_reply():
    tutor = Tutor("Because gravity slows it down by 9.8 m/s every second...")
    chat = solved_chat()
    answer = chat.say("Why does it stop rising?", tutor=tutor)
    history = tutor.calls[-1][1]
    assert history[1]["content"].startswith("[Checked by PhysicsMind's solver")
    assert "maximum height = 20.41 m" in history[1]["content"] and "**Method**" not in history[1]["content"]
    assert "PhysicsMind's checked result for this problem: maximum height = 20.41 m" in answer.text
    assert "comes from the AI and is not checked" in answer.text


def test_history_is_limited_to_the_last_three_exchanges_and_cut_short():
    messages = []
    for i in range(6):
        messages += [{"role": "user", "content": f"Question {i} " + "x" * 900},
                     {"role": "assistant", "content": f"Reply {i} " + "y" * 2000}]
    history = history_for_ai("Can you explain that again?", messages)
    assert len(history) == 6 and history[0]["content"].startswith("Question 3")
    assert all(len(m["content"]) <= 720 for m in history)
    assert sum(len(m["content"]) for m in history) <= 4800


def test_a_complete_new_question_gets_no_history():
    messages = [{"role": "user", "content": "What is kinetic energy?"}, {"role": "assistant", "content": "..."}]
    assert history_for_ai("What is Ohm's law?", messages) == []
    assert history_for_ai("Why?", messages) != []
    assert history_for_ai("Give me a question on this topic", messages) != []


def test_recognising_attempts_and_new_questions():
    assert student_attempt("I think the answer is 5 m/s²").kind == "acceleration"
    assert student_attempt("A ball is thrown straight up at 20 m/s. Find its maximum height.") is None
    assert student_attempt("What if it was thrown at 30 m/s?") is None
    assert student_attempt("Explain kinetic energy") is None
    assert is_new_question("What is momentum?") and not is_new_question("straight up")


def test_a_practice_question_is_found_in_the_ai_reply():
    text = "Here you go.\n\n**Practice question:** A stone is thrown up at 12 m/s.\nHow high does it go?\n\nWant a hint?"
    assert practice_question(text) == "A stone is thrown up at 12 m/s. How high does it go?"
    assert practice_question("No question here.") == ""


def test_feedback_on_a_follow_up_keeps_the_question_it_followed():
    messages = [{"role": "user", "content": "What is kinetic energy?"}, {"role": "assistant", "content": "..."}]
    assert feedback_question("Explain that more simply", messages).endswith(
        "(follow-up; the previous message was: What is kinetic energy?)")
    assert feedback_question("What is Ohm's law?", messages) == "What is Ohm's law?"


# --- Failures and limits ---

def test_when_the_ai_fails_mid_conversation_the_reply_says_so_and_the_conversation_goes_on():
    chat = solved_chat()
    failed = chat.say("Why does it stop rising?", tutor=Tutor(error=FAILED))
    assert failed.response_type == AI_UNAVAILABLE and "hints and checking your answers" in failed.text
    assert chat.say("I got 20.4 m").response_type == ATTEMPT_CHECK   # the checked problem is still in play


def test_the_shared_daily_allowance_stops_ai_calls_but_not_the_solver(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    monkeypatch.setenv("AI_ANSWERS_PER_DAY", "1")
    usage = DailyUsage()
    usage.record(500, 300)
    called = []
    assert ask_tutor("Why is the sky blue?", usage=usage, make_client=lambda **k: called.append(1),
                     log=lambda *a: None) == (None, None, DAILY_CAP)
    assert not called
    monkeypatch.setattr("physicsmind.answer.ask_tutor", None)  # make sure the solver path needs nothing else
    assert make_answer("A ball is thrown straight up at 20 m/s. Find its maximum height.").response_type == SOLVER


def test_the_daily_allowance_resets_the_next_day(monkeypatch):
    monkeypatch.setenv("AI_ANSWERS_PER_DAY", "1")
    days = iter(["2026-11-19", "2026-11-19", "2026-11-20"])
    usage = DailyUsage(today=lambda: next(days))
    usage.record(10, 10)
    assert not usage.allowed() and usage.allowed()


class _Rejected(Exception):
    status_code = 429


def _fake_clients(behaviours, sent):
    def make_client(**kwargs):
        def create(**request):
            sent.append(request["messages"])
            outcome = behaviours.pop(0)
            if isinstance(outcome, Exception):
                raise outcome
            return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=outcome))], model="m",
                                   usage=SimpleNamespace(prompt_tokens=900, completion_tokens=300))
        return SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    return make_client


def test_a_short_per_minute_limit_is_retried_once_and_token_use_is_logged(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    sent, waits, logged, usage = [], [], [], DailyUsage()
    clients = _fake_clients([_Rejected("Rate limit reached ... Please try again in 90ms."), "An answer."], sent)
    history = [{"role": "user", "content": "What is kinetic energy?"}, {"role": "assistant", "content": "Energy of motion."}]
    answer = ask_tutor("Explain that more simply", history=history, providers=PROVIDERS[:1], make_client=clients,
                       log=logged.append, usage=usage, sleep=waits.append)
    assert answer[0] == "An answer." and len(waits) == 1 and waits[0] < 1
    assert [m["role"] for m in sent[-1]] == ["system", "user", "assistant", "user"]
    assert usage.tokens == 1200 and usage.answers == 1
    assert any("900 tokens sent (2 earlier messages), 300 written" in line for line in logged)
    assert not any("Explain that more simply" in line or "kinetic" in line for line in logged)   # no content in logs


def test_a_long_wait_is_not_retried(monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    waits = []
    clients = _fake_clients([_Rejected("Rate limit reached ... Please try again in 7m12s.")], [])
    result = ask_tutor("q", providers=PROVIDERS[:1], make_client=clients, log=lambda *a: None, usage=DailyUsage(),
                       sleep=waits.append)
    assert result[2] == "limit_reached" and waits == []


# --- In the real app: isolation between visitors, and New chat ---

@pytest.fixture
def fake_ai(monkeypatch, own_env):
    """Every AI call made by the app goes here instead of the internet, and is recorded."""
    from openai.resources.chat import completions
    monkeypatch.setenv("GROQ_API_KEY", "test-key")
    own_env.write_text("GROQ_API_KEY=test-key\n", encoding="utf-8")   # the fake key counts as PhysicsMind's own
    sent = []

    def create(self, **request):
        sent.append(request["messages"])
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="An explanation."))],
                               model="test-model", usage=SimpleNamespace(prompt_tokens=100, completion_tokens=50))
    monkeypatch.setattr(completions.Completions, "create", create)
    return sent


def _ask(app, text):
    app.chat_input[0].set_value(text).run()
    assert not app.exception
    return app


def test_two_visitors_never_see_each_others_conversation(fake_ai):
    alice = AppTest.from_file(APP, default_timeout=60).run()
    bob = AppTest.from_file(APP, default_timeout=60).run()
    _ask(alice, "What is kinetic energy?")
    _ask(bob, "Can you explain that more simply?")
    bobs_request = fake_ai[-1]
    assert [m["role"] for m in bobs_request] == ["system", "user"]
    assert not any("kinetic" in m["content"] for m in bobs_request)


def test_new_chat_clears_the_conversation(fake_ai):
    app = AppTest.from_file(APP, default_timeout=60).run()
    _ask(app, "What is kinetic energy?")
    _ask(app, "Can you explain that more simply?")
    # instructions, then the conversation (PhysicsMind's notes are off for students, owner 4 Dec 2026)
    assert [m["role"] for m in fake_ai[-1]] == ["system", "user", "assistant", "user"]
    next(b for b in app.button if "New chat" in b.label).click().run()
    _ask(app, "Can you explain that more simply?")
    assert [m["role"] for m in fake_ai[-1]] == ["system", "user"]


def test_in_the_app_a_clarification_reply_and_an_attempt_are_answered_by_code(fake_ai):
    app = AppTest.from_file(APP, default_timeout=60).run()
    _ask(app, "A ball is thrown at 20 m/s. Find its maximum height.")
    _ask(app, "straight up")
    _ask(app, "I think it's 20.4 m")
    replies = [m.markdown[0].value for m in app.chat_message if m.name == "assistant"]
    assert "**Answer: 20.41 m**" in replies[1] and "✅ **Right.**" in replies[2]
    assert fake_ai == [] and app.session_state.ai_used == 0


# --- The scripted evaluation, offline ---

def test_every_scripted_conversation_reaches_the_right_part_with_the_right_history():
    from evals.converse import main
    assert main(["--offline"]) == 0


# --- Regressions from the live 0.5 evaluation (evals/conversation-run-2026-11-19.md) ---
# The texts below are the AI's own words from that run, copied exactly.

C07_REPLY = ("**Practice question:**  \nA ball is thrown straight upward from ground level with an initial speed of "
             "$15\\ \\text{m/s}$.  \nAssume the acceleration due to gravity is $g = 9.8\\ \\text{m/s}^2$ (downward).  \n"
             "Ignoring air resistance, calculate the maximum height the ball reaches above the launch point.\n\n"
             "Want a worked example, a simpler version, or another practice question?")
C08_REPLY = ("**Practice question:**  \nA soccer ball is kicked from ground level with an initial speed of "
             "$20\\ \\text{m/s}$ at an angle of $35^\\circ$ above the horizontal. Using $g = 9.81\\ \\text{m/s}^2$, "
             "calculate the total time the ball stays in the air before it lands back on the ground.  \n\n"
             "Want a worked example, a simpler version, or another practice question?")


def test_live_practice_questions_written_in_latex_become_plain_text_the_reader_can_solve():
    from physicsmind.reader import SOLVABLE, read_question
    c07, c08 = practice_question(C07_REPLY), practice_question(C08_REPLY)
    assert "15 m/s" in c07 and "g = 9.8 m/s²" in c07 and "$" not in c07 and "\\" not in c07
    assert "20 m/s" in c08 and "35°" in c08 and "g = 9.81 m/s²" in c08
    assert read_question(c07).status == SOLVABLE and read_question(c08).status == SOLVABLE


@pytest.mark.parametrize("reply, right, wrong", [(C07_REPLY, "I got 11.48 m", "I got 17.2 m"),
                                                 (C08_REPLY, "I think it's 2.34 s", "I think it's 3.5 s")])
def test_attempts_at_the_live_practice_questions_are_checked_by_code(reply, right, wrong):
    chat = Chat(Tutor(reply))
    chat.say("Give me a question to try.")
    answer = chat.say(right, tutor=no_ai)
    assert answer.response_type == ATTEMPT_CHECK and "✅ **Right.**" in answer.text
    answer = chat.say(wrong, tutor=no_ai)
    assert answer.response_type == ATTEMPT_CHECK and "❌" in answer.text
    assert chat.say("Can I have a hint?", tutor=no_ai).response_type == HINT
    assert chat.say("show me the solution", tutor=no_ai).response_type == SOLVER


def test_a_practice_question_with_maths_the_reader_cannot_use_stays_with_the_ai():
    chat = Chat(Tutor("**Practice question:** A block slides down a slope at $\\theta = \\frac{\\pi}{6}$. "
                      "Find its acceleration."))
    chat.say("Give me a question to try.")
    tutor = Tutor()
    assert chat.say("I got 4.9 m/s²", tutor=tutor).response_type == AI_TUTOR and tutor.calls


def test_formulas_inside_a_table_stay_inline_and_others_still_become_blocks():
    from physicsmind.answer import streamlit_math
    table = ("| Quantity | Formula |\n|---|---|\n| Speed | $$v = \\frac{d}{t}$$ |\n"
             "| Velocity | \\[\\vec v = \\frac{\\Delta \\vec s}{t}\\] |\n\nAfter the table:\n$$a = \\frac{\\Delta v}{t}$$")
    out = streamlit_math(table).splitlines()
    assert "| Speed | $v = \\frac{d}{t}$ |" in out
    assert "| Velocity | $\\vec v = \\frac{\\Delta \\vec s}{t}$ |" in out
    assert out[-3:] == ["$$", "a = \\frac{\\Delta v}{t}", "$$"]
    assert "Speed is $v$ here." in streamlit_math("Speed is \\(v\\) here.")


def test_units_written_in_brackets_maths_are_tidied_after_conversion():
    # C04: "metres per second, m s$^{-1}$" survived, because "\\(^{-1}\\)" only became "$^{-1}$" after the tidy step.
    answer = make_answer("What is kinetic energy?",
                         tutor=Tutor("$v$ = speed (metres per second,\u202fm\u202fs\\(^{-1}\\))"))
    assert "m/s" in answer.text and "^{-1}" not in answer.text


KE = [{"role": "user", "content": "What is kinetic energy?"},
      {"role": "assistant", "content": "Kinetic energy is ...", "response_type": AI_TUTOR, "problem": ""}]


@pytest.mark.parametrize("follow_up", [
    "What happens then?", "Then what is the speed?", "Why is v squared?", "What does m stand for?", "What is the unit?",
    "So what is the unit?", "Can you show the derivation?", "Why half?", "What if the mass doubles?",
    "Explain with a table", "Can you make a table?", "Why do you square the velocity?", "What does the symbol mean?",
    "what do you mean by work?", "What would the energy be for a 2 kg ball at 3 m/s?", "Where did the 2 come from?",
    "What is the derivation?", "Explain like I'm 10", "Why is the formula like that?", "In that case what is it for 2 kg?"])
def test_follow_ups_without_it_or_that_still_get_the_conversation(follow_up):
    assert history_for_ai(follow_up, KE) != []


@pytest.mark.parametrize("new_topic", [
    "What is Ohm's law?", "What is momentum?", "Why is the sky blue?", "What is the formula for electrical power?",
    "Explain Newton's third law", "How does a rocket work?", "What is the unit of force?", "Define pressure",
    "What is the speed of light?"])
def test_a_new_subject_still_starts_a_fresh_topic(new_topic):
    assert history_for_ai(new_topic, KE) == []


def test_the_rules_added_after_the_live_concept_answers_are_in_the_instructions():
    from physicsmind.tutor import SYSTEM_PROMPT
    for rule in ("only if it truly works the same way", "show the sum", "must give exactly their number", "no $",
                 "check every claim, number and comparison", "If PhysicsMind's notes are given"):
        assert rule in SYSTEM_PROMPT, rule
    # The heat and orbit sentences moved into PhysicsMind's notes (physicsmind/data/notes.json), sent with those topics.
    from physicsmind.notes import choose, instructions
    assert "Heat is energy transferred" in instructions(choose("What is the difference between heat and temperature?"))
    assert "it does not spiral in or crash" in instructions(choose("Why doesn't the Moon fall down?"))


def test_per_square_metre_units_are_written_the_school_way():
    # K10 in the second live run: "newtons per square metre, N m⁻²".
    from physicsmind.answer import tidy_text
    assert tidy_text("pressure (N m⁻²), density (kg m⁻³)") == "pressure (N/m²), density (kg/m³)"


FINAL_RUN_C08 = ("**Practice question:**  \nA soccer ball is kicked from ground level with an initial speed of "
                 "20\u202fm/s at an angle of 35° above the horizontal.  \nTake $g = 9.8\\ \\text{m/s}^2$.  \n\n"
                 "Calculate the total time the ball stays in the air before it lands back on the ground.  \n\n"
                 "Want a worked example, a simpler version, or another practice question?")


def test_a_practice_question_with_bracket_maths_becomes_plain_text():
    # Groq's own words, 19 Nov 2026: "Take \(g = 9.8\ \text{m/s}^2\)."
    reply = ("**Practice question:**  \nA ball is thrown straight upward from ground level with an initial speed of "
             "20\u202fm/s.  \nTake \\(g = 9.8\\ \\text{m/s}^2\\).  \nWhat is the maximum height the ball reaches "
             "above the launch point?  \n\nWant a worked example, a simpler version, or another practice question?")
    question = practice_question(reply)
    assert "Take g = 9.8 m/s²." in question and "\\" not in question
    chat = Chat(Tutor(reply))
    chat.say("Give me a practice question.")
    assert "✅ **Right.**" in chat.say("I got 20.41 m", tutor=no_ai).text


def test_a_practice_question_spread_over_paragraphs_is_read_whole_and_the_offer_is_left_out():
    from physicsmind.reader import SOLVABLE, read_question
    question = practice_question(FINAL_RUN_C08)
    assert question.endswith("lands back on the ground.") and "Want" not in question
    assert read_question(question).status == SOLVABLE
    chat = Chat(Tutor(FINAL_RUN_C08))
    chat.say("Give me a practice question on the time of flight.")
    assert chat.say("I got 2.34 s", tutor=no_ai).response_type == ATTEMPT_CHECK
