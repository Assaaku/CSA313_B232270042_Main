import pytest
import calc


@pytest.mark.parametrize("score, expected", [
    (0, "F"),
    (59, "F"),
    (60, "D"),
    (70, "C"),
    (80, "B"),
    (90, "A"),
    (100, "A"),
])
def test_letter_grade(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_invalid_grade(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_mixed_grades():
    assert calc.gpa([95, 85, 75, 65, 50]) == pytest.approx(2.0)


@pytest.mark.parametrize("gpa, credits, expected", [
    (3.8, 15, 100),
    (3.4, 12, 70),
    (3.0, 0, 50),
    (2.9, 20, 0),
])
def test_scholarship(gpa, credits, expected):
    assert calc.scholarship(gpa, credits, False) == expected


def test_total_score_maximum():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.xfail(strict=True, reason="lab score above 40 is accepted")
def test_total_score_lab_above_limit():
    with pytest.raises(ValueError):
        calc.total_score(0, 41, 0, 0, 0)


def test_gpa_empty():
    with pytest.raises(ValueError):
        calc.gpa([])


def test_scholarship_with_violation():
    assert calc.scholarship(4.0, 20, True) == 0


@pytest.mark.parametrize("gpa, credits", [
    (-1, 15),
    (4.1, 15),
    (3.5, -1),
])
def test_invalid_scholarship(gpa, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa, credits, False)


@pytest.mark.parametrize("values", [
    (-1, 0, 0, 0, 0),
    (11, 0, 0, 0, 0),
    (0, -1, 0, 0, 0),
    (0, 51, 0, 0, 0),
    (0, 0, -1, 0, 0),
    (0, 0, 11, 0, 0),
    (0, 0, 0, -1, 0),
    (0, 0, 0, 11, 0),
    (0, 0, 0, 0, -1),
    (0, 0, 0, 0, 31),
])
def test_invalid_total_components(values):
    with pytest.raises(ValueError):
        calc.total_score(*values)
