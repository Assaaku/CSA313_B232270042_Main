# AI 2 coverage iteration
AI: Claude
Model: Claude (exact model version not recorded)
Date: 2026-12-16

Review the following pytest results for your generated tests.

1. Classify each failing test as either an incorrect AI expectation
   or a real implementation bug compared to the specification.
2. Correct incorrect AI expectations.
3. Keep tests that find implementation bugs and mark those specific
   tests with pytest.mark.xfail(strict=True, reason="...").
4. Add tests targeting the missing lines and branches.
5. Do not modify calc.py.

Return the complete updated Python test file, followed by a short
Mongolian Markdown table containing:
test name, failing line, whether AI or code was incorrect, and action taken.

If there were no failures, state that clearly in the table.
If coverage was already complete, add useful specification checks.

## Actual test results
```text
============================= test session starts ==============================
platform linux -- Python 3.12.16, pytest-8.4.2, pluggy-1.7.0 -- /home/asaku/Documents/GitHub/CSA313_B232270042_Main/lab-13/venv/bin/python
cachedir: .pytest_cache
hypothesis profile 'default'
rootdir: /home/asaku/Documents/GitHub/CSA313_B232270042_Main/lab-13
configfile: pyproject.toml
plugins: platformdirs-4.15.1, hypothesis-6.170.36, cov-7.1.0
collecting ... collected 96 items

tests_ai2/test_calc.py::test_letter_grade_valid[100-A] PASSED            [  1%]
tests_ai2/test_calc.py::test_letter_grade_valid[95-A] PASSED             [  2%]
tests_ai2/test_calc.py::test_letter_grade_valid[90-A] PASSED             [  3%]
tests_ai2/test_calc.py::test_letter_grade_valid[89.99-B] PASSED          [  4%]
tests_ai2/test_calc.py::test_letter_grade_valid[85-B] PASSED             [  5%]
tests_ai2/test_calc.py::test_letter_grade_valid[80-B] PASSED             [  6%]
tests_ai2/test_calc.py::test_letter_grade_valid[79.99-C] PASSED          [  7%]
tests_ai2/test_calc.py::test_letter_grade_valid[75-C] PASSED             [  8%]
tests_ai2/test_calc.py::test_letter_grade_valid[70-C] PASSED             [  9%]
tests_ai2/test_calc.py::test_letter_grade_valid[69.99-D] PASSED          [ 10%]
tests_ai2/test_calc.py::test_letter_grade_valid[65-D] PASSED             [ 11%]
tests_ai2/test_calc.py::test_letter_grade_valid[60-D] PASSED             [ 12%]
tests_ai2/test_calc.py::test_letter_grade_valid[59.99-F] PASSED          [ 13%]
tests_ai2/test_calc.py::test_letter_grade_valid[30-F] PASSED             [ 14%]
tests_ai2/test_calc.py::test_letter_grade_valid[0-F] PASSED              [ 15%]
tests_ai2/test_calc.py::test_letter_grade_out_of_range[-0.01] PASSED     [ 16%]
tests_ai2/test_calc.py::test_letter_grade_out_of_range[-1] PASSED        [ 17%]
tests_ai2/test_calc.py::test_letter_grade_out_of_range[-100] PASSED      [ 18%]
tests_ai2/test_calc.py::test_letter_grade_out_of_range[100.01] PASSED    [ 19%]
tests_ai2/test_calc.py::test_letter_grade_out_of_range[101] PASSED       [ 20%]
tests_ai2/test_calc.py::test_letter_grade_out_of_range[1000] PASSED      [ 21%]
tests_ai2/test_calc.py::test_gpa_valid[scores0-4.0] PASSED               [ 22%]
tests_ai2/test_calc.py::test_gpa_valid[scores1-3.0] PASSED               [ 23%]
tests_ai2/test_calc.py::test_gpa_valid[scores2-2.0] PASSED               [ 25%]
tests_ai2/test_calc.py::test_gpa_valid[scores3-1.0] PASSED               [ 26%]
tests_ai2/test_calc.py::test_gpa_valid[scores4-0.0] PASSED               [ 27%]
tests_ai2/test_calc.py::test_gpa_valid[scores5-3.5] PASSED               [ 28%]
tests_ai2/test_calc.py::test_gpa_valid[scores6-2.0] PASSED               [ 29%]
tests_ai2/test_calc.py::test_gpa_valid[scores7-4.0] PASSED               [ 30%]
tests_ai2/test_calc.py::test_gpa_valid[scores8-0.0] PASSED               [ 31%]
tests_ai2/test_calc.py::test_gpa_valid[scores9-3.5] PASSED               [ 32%]
tests_ai2/test_calc.py::test_gpa_valid[scores10-0.5] PASSED              [ 33%]
tests_ai2/test_calc.py::test_gpa_empty_list PASSED                       [ 34%]
tests_ai2/test_calc.py::test_gpa_invalid_score_in_list[scores0] PASSED   [ 35%]
tests_ai2/test_calc.py::test_gpa_invalid_score_in_list[scores1] PASSED   [ 36%]
tests_ai2/test_calc.py::test_gpa_invalid_score_in_list[scores2] PASSED   [ 37%]
tests_ai2/test_calc.py::test_gpa_invalid_score_in_list[scores3] PASSED   [ 38%]
tests_ai2/test_calc.py::test_scholarship_tiers[4.0-15-100] PASSED        [ 39%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.8-15-100] PASSED        [ 40%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.8-30-100] PASSED        [ 41%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.79-15-70] PASSED        [ 42%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.8-14-70] PASSED         [ 43%]
tests_ai2/test_calc.py::test_scholarship_tiers[4.0-12-70] PASSED         [ 44%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.4-12-70] PASSED         [ 45%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.5-13-70] PASSED         [ 46%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.39-12-50] PASSED        [ 47%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.4-11-50] PASSED         [ 48%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.0-0-50] PASSED          [ 50%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.0-20-50] PASSED         [ 51%]
tests_ai2/test_calc.py::test_scholarship_tiers[3.2-5-50] PASSED          [ 52%]
tests_ai2/test_calc.py::test_scholarship_tiers[2.99-20-0] PASSED         [ 53%]
tests_ai2/test_calc.py::test_scholarship_tiers[0-0-0] PASSED             [ 54%]
tests_ai2/test_calc.py::test_scholarship_tiers[2.0-18-0] PASSED          [ 55%]
tests_ai2/test_calc.py::test_scholarship_tiers[0-30-0] PASSED            [ 56%]
tests_ai2/test_calc.py::test_scholarship_violation_always_zero[4.0-20] PASSED [ 57%]
tests_ai2/test_calc.py::test_scholarship_violation_always_zero[3.5-12] PASSED [ 58%]
tests_ai2/test_calc.py::test_scholarship_violation_always_zero[3.0-10] PASSED [ 59%]
tests_ai2/test_calc.py::test_scholarship_violation_always_zero[0-0] PASSED [ 60%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[False--0.01-10] PASSED [ 61%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[False-4.01-10] PASSED [ 62%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[False--1-15] PASSED [ 63%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[False-5-15] PASSED [ 64%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[False-3.5--1] PASSED [ 65%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[False-3.5--0.01] PASSED [ 66%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[True--0.01-10] PASSED [ 67%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[True-4.01-10] PASSED [ 68%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[True--1-15] PASSED [ 69%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[True-5-15] PASSED [ 70%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[True-3.5--1] PASSED [ 71%]
tests_ai2/test_calc.py::test_scholarship_invalid_input[True-3.5--0.01] PASSED [ 72%]
tests_ai2/test_calc.py::test_total_score_valid[args0-0] PASSED           [ 73%]
tests_ai2/test_calc.py::test_total_score_valid[args1-100] PASSED         [ 75%]
tests_ai2/test_calc.py::test_total_score_valid[args2-50] PASSED          [ 76%]
tests_ai2/test_calc.py::test_total_score_valid[args3-10] PASSED          [ 77%]
tests_ai2/test_calc.py::test_total_score_valid[args4-40] PASSED          [ 78%]
tests_ai2/test_calc.py::test_total_score_valid[args5-10] PASSED          [ 79%]
tests_ai2/test_calc.py::test_total_score_valid[args6-10] PASSED          [ 80%]
tests_ai2/test_calc.py::test_total_score_valid[args7-30] PASSED          [ 81%]
tests_ai2/test_calc.py::test_total_score_valid[args8-84] PASSED          [ 82%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args0] PASSED      [ 83%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args1] PASSED      [ 84%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args2] PASSED      [ 85%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args3] FAILED      [ 86%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args4] FAILED      [ 87%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args5] FAILED      [ 88%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args6] PASSED      [ 89%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args7] PASSED      [ 90%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args8] PASSED      [ 91%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args9] PASSED      [ 92%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args10] PASSED     [ 93%]
tests_ai2/test_calc.py::test_total_score_out_of_range[args11] PASSED     [ 94%]
tests_ai2/test_calc.py::test_total_score_always_between_0_and_100[args0] PASSED [ 95%]
tests_ai2/test_calc.py::test_total_score_always_between_0_and_100[args1] PASSED [ 96%]
tests_ai2/test_calc.py::test_total_score_always_between_0_and_100[args2] PASSED [ 97%]
tests_ai2/test_calc.py::test_total_score_always_between_0_and_100[args3] PASSED [ 98%]
tests_ai2/test_calc.py::test_grade_to_scholarship_flow PASSED            [100%]

=================================== FAILURES ===================================
_____________________ test_total_score_out_of_range[args3] _____________________

args = (0, 40.01, 0, 0, 0)

    @pytest.mark.parametrize(
        "args",
        [
            (-1, 0, 0, 0, 0), (10.01, 0, 0, 0, 0),        # attendance
            (0, -1, 0, 0, 0), (0, 40.01, 0, 0, 0),        # lab (spec max 40)
            (0, 41, 0, 0, 0), (0, 50, 0, 0, 0),
            (0, 0, -1, 0, 0), (0, 0, 10.01, 0, 0),        # quiz1
            (0, 0, 0, -1, 0), (0, 0, 0, 10.01, 0),        # quiz2
            (0, 0, 0, 0, -1), (0, 0, 0, 0, 30.01),        # exam
        ],
    )
    def test_total_score_out_of_range(args):
>       with pytest.raises(ValueError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'ValueError'>

tests_ai2/test_calc.py:129: Failed
_____________________ test_total_score_out_of_range[args4] _____________________

args = (0, 41, 0, 0, 0)

    @pytest.mark.parametrize(
        "args",
        [
            (-1, 0, 0, 0, 0), (10.01, 0, 0, 0, 0),        # attendance
            (0, -1, 0, 0, 0), (0, 40.01, 0, 0, 0),        # lab (spec max 40)
            (0, 41, 0, 0, 0), (0, 50, 0, 0, 0),
            (0, 0, -1, 0, 0), (0, 0, 10.01, 0, 0),        # quiz1
            (0, 0, 0, -1, 0), (0, 0, 0, 10.01, 0),        # quiz2
            (0, 0, 0, 0, -1), (0, 0, 0, 0, 30.01),        # exam
        ],
    )
    def test_total_score_out_of_range(args):
>       with pytest.raises(ValueError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'ValueError'>

tests_ai2/test_calc.py:129: Failed
_____________________ test_total_score_out_of_range[args5] _____________________

args = (0, 50, 0, 0, 0)

    @pytest.mark.parametrize(
        "args",
        [
            (-1, 0, 0, 0, 0), (10.01, 0, 0, 0, 0),        # attendance
            (0, -1, 0, 0, 0), (0, 40.01, 0, 0, 0),        # lab (spec max 40)
            (0, 41, 0, 0, 0), (0, 50, 0, 0, 0),
            (0, 0, -1, 0, 0), (0, 0, 10.01, 0, 0),        # quiz1
            (0, 0, 0, -1, 0), (0, 0, 0, 10.01, 0),        # quiz2
            (0, 0, 0, 0, -1), (0, 0, 0, 0, 30.01),        # exam
        ],
    )
    def test_total_score_out_of_range(args):
>       with pytest.raises(ValueError):
             ^^^^^^^^^^^^^^^^^^^^^^^^^
E       Failed: DID NOT RAISE <class 'ValueError'>

tests_ai2/test_calc.py:129: Failed
================================ tests coverage ================================
_______________ coverage: platform linux, python 3.12.16-final-0 _______________

Name      Stmts   Miss Branch BrPart  Cover   Missing
-----------------------------------------------------
calc.py      39      0     30      0   100%
-----------------------------------------------------
TOTAL        39      0     30      0   100%
Coverage JSON written to file results/cov-ai2-before.json
=========================== short test summary info ============================
FAILED tests_ai2/test_calc.py::test_total_score_out_of_range[args3] - Failed:...
FAILED tests_ai2/test_calc.py::test_total_score_out_of_range[args4] - Failed:...
FAILED tests_ai2/test_calc.py::test_total_score_out_of_range[args5] - Failed:...
========================= 3 failed, 93 passed in 0.23s =========================
```
## Existing tests
```python
import pytest

from calc import letter_grade, gpa, scholarship, total_score


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (95, "A"), (90, "A"),
        (89.99, "B"), (85, "B"), (80, "B"),
        (79.99, "C"), (75, "C"), (70, "C"),
        (69.99, "D"), (65, "D"), (60, "D"),
        (59.99, "F"), (30, "F"), (0, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([95, 85], 3.5),            # A, B
        ([90, 80, 70, 60, 0], 2.0), # 4+3+2+1+0 = 10 / 5
        ([100, 100, 100], 4.0),
        ([0, 0], 0.0),
        ([89.99, 90], 3.5),         # B, A
        ([59.99, 60], 0.5),         # F, D
    ],
)
def test_gpa_valid(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize("scores", [[-1], [101], [90, 101], [50, -0.5]])
def test_gpa_invalid_score_in_list(scores):
    with pytest.raises(ValueError):
        gpa(scores)


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "g, credits, expected",
    [
        # 100% tier: gpa >= 3.8 and credits >= 15
        (4.0, 15, 100), (3.8, 15, 100), (3.8, 30, 100),
        (3.79, 15, 70),     # gpa just below 3.8 -> 70% tier
        (3.8, 14, 70),      # credits just below 15 -> 70% tier
        (4.0, 12, 70),
        # 70% tier: gpa >= 3.4 and credits >= 12
        (3.4, 12, 70), (3.5, 13, 70),
        (3.39, 12, 50),     # gpa just below 3.4
        (3.4, 11, 50),      # credits just below 12
        # 50% tier: gpa >= 3.0
        (3.0, 0, 50), (3.0, 20, 50), (3.2, 5, 50),
        (2.99, 20, 0),      # just below 3.0
        # no scholarship
        (0, 0, 0), (2.0, 18, 0), (0, 30, 0),
    ],
)
def test_scholarship_tiers(g, credits, expected):
    assert scholarship(g, credits, False) == expected


@pytest.mark.parametrize("g, credits", [(4.0, 20), (3.5, 12), (3.0, 10), (0, 0)])
def test_scholarship_violation_always_zero(g, credits):
    assert scholarship(g, credits, True) == 0


@pytest.mark.parametrize(
    "g, credits",
    [(-0.01, 10), (4.01, 10), (-1, 15), (5, 15), (3.5, -1), (3.5, -0.01)],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input(g, credits, violation):
    with pytest.raises(ValueError):
        scholarship(g, credits, violation)


# ----------------------------------------------------------------- total_score
@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),   # maximum
        ((5, 20, 5, 5, 15), 50),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((8, 35, 9, 7, 25), 84),
    ],
)
def test_total_score_valid(args, expected):
    assert total_score(*args) == expected


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0), (10.01, 0, 0, 0, 0),        # attendance
        (0, -1, 0, 0, 0), (0, 40.01, 0, 0, 0),        # lab (spec max 40)
        (0, 41, 0, 0, 0), (0, 50, 0, 0, 0),
        (0, 0, -1, 0, 0), (0, 0, 10.01, 0, 0),        # quiz1
        (0, 0, 0, -1, 0), (0, 0, 0, 10.01, 0),        # quiz2
        (0, 0, 0, 0, -1), (0, 0, 0, 0, 30.01),        # exam
    ],
)
def test_total_score_out_of_range(args):
    with pytest.raises(ValueError):
        total_score(*args)


@pytest.mark.parametrize(
    "args",
    [(10, 40, 10, 10, 30), (10, 40, 0, 0, 0), (0, 0, 0, 0, 0), (7, 33, 8, 9, 21)],
)
def test_total_score_always_between_0_and_100(args):
    assert 0 <= total_score(*args) <= 100


# --------------------------------------------------------------- integration
def test_grade_to_scholarship_flow():
    g = gpa([95, 92, 90])  # all A -> 4.0
    assert scholarship(g, 15, False) == 100
```
## Original module
```python
"""
Лаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).

СПЕЦИФИКАЦИ (oracle):
  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",
                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.
  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);
                       хоосон жагсаалтад ValueError.
  scholarship(gpa_val, credits, has_violation):
                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;
                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.
                       gpa 0-4, credits 0+ гадуур бол ValueError.
  total_score(att, lab, quiz1, quiz2, exam):
                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,
                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.
                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.

АНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.
"""


def letter_grade(score):
    if score < 0 or score > 100:
        raise ValueError(f"Оноо 0-100 хооронд байх ёстой: {score}")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


_POINTS = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


def gpa(scores):
    if not scores:
        raise ValueError("Дүнгүй голч бодох боломжгүй")
    return sum(_POINTS[letter_grade(s)] for s in scores) / len(scores)


def scholarship(gpa_val, credits, has_violation):
    if gpa_val < 0 or gpa_val > 4 or credits < 0:
        raise ValueError("Буруу оролт")
    if has_violation:
        return 0
    if gpa_val >= 3.8 and credits >= 15:
        return 100
    if gpa_val >= 3.4 and credits >= 12:
        return 70
    if gpa_val >= 3.0:
        return 50
    return 0


def total_score(att, lab, quiz1, quiz2, exam):
    if att < 0 or att > 10:
        raise ValueError("Ирц 0-10 хооронд")
    if lab < 0 or lab > 50:
        raise ValueError("Лаб 0-40 хооронд")
    if quiz1 < 0 or quiz1 > 10 or quiz2 < 0 or quiz2 > 10:
        raise ValueError("Сорил 0-10 хооронд")
    if exam < 0 or exam > 30:
        raise ValueError("Шалгалт 0-30 хооронд")
    return att + lab + quiz1 + quiz2 + exam
```
