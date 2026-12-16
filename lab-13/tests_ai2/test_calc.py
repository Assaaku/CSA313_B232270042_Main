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
