import itertools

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
        # extra boundary checks
        (89.999999, "B"), (79.999999, "C"), (69.999999, "D"), (59.999999, "F"),
        (90.0, "A"), (0.0, "F"), (0.01, "F"),
    ],
)
def test_letter_grade_valid(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


def test_letter_grade_is_monotonic():
    order = "FDCBA"
    prev = 0
    for s in range(0, 101):
        idx = order.index(letter_grade(s))
        assert idx >= prev
        prev = idx


# ------------------------------------------------------------------------- gpa
@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([95, 85], 3.5),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0], 0.0),
        ([89.99, 90], 3.5),
        ([59.99, 60], 0.5),
        # extra spec checks
        ([100, 0], 2.0),
        ([90, 90, 80], (4 + 4 + 3) / 3),
        ((95, 85), 3.5),  # tuple input also works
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


@pytest.mark.parametrize("scores", [[0], [59.99], [60, 95], [100, 100, 0], [1, 99]])
def test_gpa_always_between_0_and_4(scores):
    assert 0 <= gpa(scores) <= 4


# ----------------------------------------------------------------- scholarship
@pytest.mark.parametrize(
    "g, credits, expected",
    [
        (4.0, 15, 100), (3.8, 15, 100), (3.8, 30, 100),
        (3.79, 15, 70),
        (3.8, 14, 70),
        (4.0, 12, 70),
        (3.4, 12, 70), (3.5, 13, 70),
        (3.39, 12, 50),
        (3.4, 11, 50),
        (3.0, 0, 50), (3.0, 20, 50), (3.2, 5, 50),
        (2.99, 20, 0),
        (0, 0, 0), (2.0, 18, 0), (0, 30, 0),
        # extra spec checks
        (4, 0, 50),          # max GPA, no credits -> only the 50% tier
        (3.8, 14.99, 70),    # fractional credits just below 15
        (3.4, 11.99, 50),    # fractional credits just below 12
        (3.8, 15.0, 100),
    ],
)
def test_scholarship_tiers(g, credits, expected):
    assert scholarship(g, credits, False) == expected


@pytest.mark.parametrize("g, credits", [(4.0, 20), (3.5, 12), (3.0, 10), (0, 0), (4, 15)])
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


def test_scholarship_result_is_one_of_known_tiers():
    for g in (0, 1.5, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0):
        for c in (0, 11, 12, 14, 15, 30):
            for v in (False, True):
                assert scholarship(g, c, v) in (0, 50, 70, 100)


def test_scholarship_never_decreases_with_gpa():
    for c in (0, 12, 15):
        prev = 0
        for g in (0, 2.99, 3.0, 3.39, 3.4, 3.79, 3.8, 4.0):
            cur = scholarship(g, c, False)
            assert cur >= prev
            prev = cur


# ----------------------------------------------------------------- total_score
@pytest.mark.parametrize(
    "args, expected",
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
        ((10, 0, 0, 0, 0), 10),
        ((0, 40, 0, 0, 0), 40),
        ((0, 0, 10, 0, 0), 10),
        ((0, 0, 0, 10, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((8, 35, 9, 7, 25), 84),
        # extra: each component exactly at its upper limit is valid
        ((10, 0, 0, 0, 0), 10),
        ((0, 0, 0, 0, 30), 30),
        ((0.5, 0.5, 0.5, 0.5, 0.5), 2.5),
    ],
)
def test_total_score_valid(args, expected):
    assert total_score(*args) == pytest.approx(expected)


# Cases the implementation rejects correctly (lab upper bound handled separately below)
@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0), (10.01, 0, 0, 0, 0),   # attendance
        (0, -1, 0, 0, 0), (0, -0.01, 0, 0, 0),   # lab lower bound
        (0, 0, -1, 0, 0), (0, 0, 10.01, 0, 0),   # quiz1
        (0, 0, 0, -1, 0), (0, 0, 0, 10.01, 0),   # quiz2
        (0, 0, 0, 0, -1), (0, 0, 0, 0, 30.01),   # exam
        (11, 0, 0, 0, 0), (0, 0, 11, 0, 0), (0, 0, 0, 11, 0), (0, 0, 0, 0, 31),
    ],
)
def test_total_score_out_of_range(args):
    with pytest.raises(ValueError):
        total_score(*args)


# --- Real implementation bug: calc.py uses `lab > 50`, spec says lab is 0-40 ---
@pytest.mark.xfail(
    strict=True,
    reason="calc.py: lab > 50 is checked, but spec says lab must be 0-40",
)
@pytest.mark.parametrize("lab", [40.01, 41, 45, 50])
def test_total_score_lab_above_40_rejected(lab):
    with pytest.raises(ValueError):
        total_score(0, lab, 0, 0, 0)


@pytest.mark.xfail(
    strict=True,
    reason="calc.py: lab=50 with other maximums returns 110, spec says result is ALWAYS 0-100",
)
def test_total_score_never_exceeds_100_even_with_large_lab():
    # Per spec: either reject the input (ValueError) or return a value <= 100.
    try:
        result = total_score(10, 50, 10, 10, 30)
    except ValueError:
        return
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "args",
    [(10, 40, 10, 10, 30), (10, 40, 0, 0, 0), (0, 0, 0, 0, 0), (7, 33, 8, 9, 21)],
)
def test_total_score_always_between_0_and_100(args):
    assert 0 <= total_score(*args) <= 100


def test_total_score_grid_of_valid_inputs_within_0_100():
    att = (0, 5, 10)
    lab = (0, 20, 40)
    quiz = (0, 5, 10)
    exam = (0, 15, 30)
    for a, l, q1, q2, e in itertools.product(att, lab, quiz, quiz, exam):
        assert 0 <= total_score(a, l, q1, q2, e) <= 100


def test_total_score_is_sum_of_components():
    assert total_score(7, 33, 8, 9, 21) == 7 + 33 + 8 + 9 + 21


# --------------------------------------------------------------- integration
def test_grade_to_scholarship_flow():
    g = gpa([95, 92, 90])
    assert scholarship(g, 15, False) == 100


def test_grade_to_scholarship_flow_mixed():
    g = gpa([95, 85, 85, 85])  # (4+3+3+3)/4 = 3.25
    assert scholarship(g, 18, False) == 50
    assert scholarship(g, 18, True) == 0
