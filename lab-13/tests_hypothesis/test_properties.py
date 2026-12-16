import pytest
from hypothesis import given, example, strategies as st
import calc


SCORE = st.integers(min_value=0, max_value=100)

VALID = st.tuples(
    st.integers(0, 10),
    st.integers(0, 40),
    st.integers(0, 10),
    st.integers(0, 10),
    st.integers(0, 30),
)

EXCESS = st.integers(1, 100)


@given(score=SCORE)
def test_grade_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(a=SCORE, b=SCORE)
def test_grade_monotonic(a, b):
    order = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
    low, high = sorted((a, b))

    assert order[calc.letter_grade(low)] <= order[calc.letter_grade(high)]


@given(excess=EXCESS)
def test_grade_invalid(excess):
    with pytest.raises(ValueError):
        calc.letter_grade(-excess)

    with pytest.raises(ValueError):
        calc.letter_grade(100 + excess)


@given(scores=st.lists(SCORE, min_size=1, max_size=20))
def test_gpa_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(SCORE, min_size=1, max_size=20))
def test_gpa_order_independent(scores):
    assert calc.gpa(scores) == pytest.approx(calc.gpa(scores[::-1]))


def test_empty_gpa():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(
    gpa=st.floats(0, 4, allow_nan=False),
    credits=st.integers(0, 60),
    violation=st.booleans(),
)
def test_scholarship_valid_set(gpa, credits, violation):
    assert calc.scholarship(gpa, credits, violation) in {0, 50, 70, 100}


@given(
    gpa=st.floats(0, 4, allow_nan=False),
    credits=st.integers(0, 60),
)
def test_violation_removes_scholarship(gpa, credits):
    assert calc.scholarship(gpa, credits, True) == 0


@given(a=st.floats(0, 4, allow_nan=False),
       b=st.floats(0, 4, allow_nan=False),
       credits=st.integers(0, 60))
def test_scholarship_monotonic(a, b, credits):
    low, high = sorted((a, b))

    assert calc.scholarship(low, credits, False) <= \
           calc.scholarship(high, credits, False)


@given(excess=EXCESS)
def test_scholarship_invalid(excess):
    with pytest.raises(ValueError):
        calc.scholarship(-excess, 15, False)

    with pytest.raises(ValueError):
        calc.scholarship(4 + excess, 15, False)

    with pytest.raises(ValueError):
        calc.scholarship(3.5, -excess, False)


@given(values=VALID)
def test_total_valid_range(values):
    result = calc.total_score(*values)

    assert 0 <= result <= 100
    assert result == sum(values)


def reject_field(valid, index, invalid):
    values = list(valid)
    values[index] = invalid

    with pytest.raises(ValueError):
        calc.total_score(*values)


@given(valid=VALID, excess=EXCESS)
def test_invalid_attendance(valid, excess):
    reject_field(valid, 0, -excess)
    reject_field(valid, 0, 10 + excess)


@given(valid=VALID, excess=EXCESS)
def test_lab_below_limit(valid, excess):
    reject_field(valid, 1, -excess)


@pytest.mark.xfail(strict=True, reason="lab scores above 40 are incorrectly accepted")
@example(valid=(0, 0, 0, 0, 0), invalid=41)
@given(valid=VALID, invalid=st.integers(41, 140))
def test_lab_above_limit(valid, invalid):
    reject_field(valid, 1, invalid)


@given(valid=VALID, excess=EXCESS)
def test_invalid_quiz1(valid, excess):
    reject_field(valid, 2, -excess)
    reject_field(valid, 2, 10 + excess)


@given(valid=VALID, excess=EXCESS)
def test_invalid_quiz2(valid, excess):
    reject_field(valid, 3, -excess)
    reject_field(valid, 3, 10 + excess)


@given(valid=VALID, excess=EXCESS)
def test_invalid_exam(valid, excess):
    reject_field(valid, 4, -excess)
    reject_field(valid, 4, 30 + excess)
