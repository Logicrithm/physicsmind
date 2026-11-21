"""Code checks the plain sums in an AI reply (physicsmind/arithmetic.py). The texts are the AI's own words from the
live 0.5 runs, 19 Nov 2026."""
import pytest

from physicsmind.answer import AI_TUTOR, make_answer
from physicsmind.arithmetic import note, wrong_sums

# "Why is the sky blue?", three separate live answers.
SKY_1 = (r"Since blue light has a wavelength about half that of red light, its scattering is roughly "
         r"$(\frac{700\text{ nm}}{450\text{ nm}})^{4}\approx10$ times stronger.")
SKY_2 = ("blue light (λ ≈ 450 nm) is scattered about **(650 nm / 450 nm)⁴ ≈ 10** "
         "times more than red light (λ ≈ 650 nm).")


@pytest.mark.parametrize("text, written, actual", [(SKY_1, "(700/450)^4", 5.86), (SKY_2, "(650/450)^4", 4.35)])
def test_the_wrong_ratios_from_the_live_runs_are_found(text, written, actual):
    [wrong] = wrong_sums(text)
    assert written in wrong.written and wrong.claimed == 10 and wrong.actual == pytest.approx(actual, abs=0.01)
    assert note(text).startswith("*🔢 PhysicsMind's code found a calculation error")
    assert "is not checked" in note(text)


@pytest.mark.parametrize("text", [
    # Correct sums from the same runs: never reported.
    r"$h = \frac{(20)^2}{2 \times 9.8} = 20.41\ \text{m}$",
    r"a = 9.8\ \text{m/s}^2 \times 0.40 = 3.92\ \text{m/s}^2",                      # m/s² is not "squared"
    r"$2g = 2 \times 9.8\ \text{m/s}^2 = 19.6\ \text{m/s}^2$",
    r"a = \frac{20-10\ \text{m/s}}{5\ \text{s}} = 2\ \text{m/s}^2",
    r"$t_{\text{total}}=\dfrac{2\times11.48\ \text{m/s}}{9.81\ \text{m/s}^2}= \dfrac{22.96}{9.81}=2.34\ \text{s}$",
    "Divide: $h = \\dfrac{900}{19.6}\\ \\text{m} \\approx 45.9\\ \\text{m}$.",
    "the wavelength is λ = 340 m/s ÷ 440 Hz ≈ 0.77 m",
    # Letters, implicit products and lone numbers are not sums and are skipped.
    r"$v_0^{2} = 900$", r"$v = 0 + (3)(8) = 24$", r"$2g = 19.6$", "about 100 times more", "$F = mg$",
    "The distance is 384 000 km.", r"$6.67 \times 10^{-11}$",
])
def test_correct_sums_and_things_that_are_not_sums_are_left_alone(text):
    assert wrong_sums(text) == [] and note(text) == ""


def test_obvious_slips_are_found_in_plain_text_too():
    assert wrong_sums("So 20 × 4 = 160 m.")[0].actual == 80
    assert wrong_sums("$\\frac{1}{2} \\times 3 \\times 64 = 192$")[0].actual == 96


def test_the_note_appears_under_an_ai_reply_and_never_claims_the_rest_is_checked():
    tutor = lambda question, history=(): (SKY_2 + "\n\nWant a worked example?", "test-model", None)  # noqa: E731
    answer = make_answer("Why is the sky blue?", tutor=tutor)
    assert answer.response_type == AI_TUTOR and answer.verification.startswith("LLM response; not independently verified")
    assert answer.text.endswith("(650/450)^4 is about 4.35, not 10. The rest of the reply is not checked.*")


def test_a_reply_with_right_sums_gets_no_note():
    tutor = lambda question, history=(): (r"$h = \frac{(20)^2}{2 \times 9.8} = 20.41$", "test-model", None)  # noqa: E731
    assert "🔢" not in make_answer("Explain the height formula", tutor=tutor).text


def test_nothing_but_arithmetic_is_ever_run():
    assert wrong_sums("__import__('os').system('echo hi') = 3") == []
    assert wrong_sums("$9^{9^{9}} = 1$") == []          # far too big: skipped, not computed


def test_a_unit_written_with_a_superscript_power_is_not_squared():
    # C06 in the live run of 21 Nov 2026: a correct sum was flagged as "9.8^2 × 0.5 is about 48, not 24".
    import json
    from pathlib import Path
    text = json.loads((Path(__file__).parent / "data" / "c06_unit_power.json").read_text(encoding="utf-8"))["text"]
    assert wrong_sums(text) == []
