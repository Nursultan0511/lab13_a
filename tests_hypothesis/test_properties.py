"""Hypothesis properties derived from calc.py's documented oracle."""

import pytest
from hypothesis import example, given, strategies as st

import calc


@given(score=st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False))
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(scores=st.lists(
    st.floats(min_value=0, max_value=100, allow_nan=False, allow_infinity=False),
    min_size=1,
    max_size=30,
))
def test_gpa_is_in_valid_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


def test_empty_gpa_raises_value_error():
    with pytest.raises(ValueError):
        calc.gpa([])


@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    credits=st.integers(min_value=0, max_value=100),
    has_violation=st.booleans(),
)
def test_scholarship_is_in_documented_output_set(gpa_val, credits, has_violation):
    assert calc.scholarship(gpa_val, credits, has_violation) in {0, 50, 70, 100}


@given(
    gpa_val=st.floats(min_value=0, max_value=4, allow_nan=False, allow_infinity=False),
    credits=st.tuples(st.integers(0, 100), st.integers(0, 100)),
)
def test_scholarship_is_monotonic_in_credits(gpa_val, credits):
    lower, upper = sorted(credits)
    assert calc.scholarship(gpa_val, lower, False) <= calc.scholarship(gpa_val, upper, False)


@given(
    att=st.integers(0, 10), lab=st.integers(0, 40),
    quiz1=st.integers(0, 10), quiz2=st.integers(0, 10), exam=st.integers(0, 30),
)
def test_total_score_equals_sum_and_is_bounded(att, lab, quiz1, quiz2, exam):
    total = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert total == att + lab + quiz1 + quiz2 + exam
    assert 0 <= total <= 100


@example(value=-1)
@example(value=11)
@given(value=st.one_of(st.integers(max_value=-1), st.integers(min_value=11)))
def test_total_score_rejects_attendance_below_and_above_range(value):
    args = (value, 0, 0, 0, 0)
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.xfail(strict=True, reason="calc.total_score accepts lab=41 despite the documented 0..40 limit")
@example(value=-1)
@example(value=41)
@given(value=st.one_of(st.integers(max_value=-1), st.integers(min_value=41)))
def test_total_score_rejects_lab_below_and_above_range(value):
    args = (0, value, 0, 0, 0)
    with pytest.raises(ValueError):
        calc.total_score(*args)


@example(value=-1)
@example(value=11)
@given(value=st.one_of(st.integers(max_value=-1), st.integers(min_value=11)))
def test_total_score_rejects_quiz1_below_and_above_range(value):
    args = (0, 0, value, 0, 0)
    with pytest.raises(ValueError):
        calc.total_score(*args)


@example(value=-1)
@example(value=11)
@given(value=st.one_of(st.integers(max_value=-1), st.integers(min_value=11)))
def test_total_score_rejects_quiz2_below_and_above_range(value):
    args = (0, 0, 0, value, 0)
    with pytest.raises(ValueError):
        calc.total_score(*args)


@example(value=-1)
@example(value=31)
@given(value=st.one_of(st.integers(max_value=-1), st.integers(min_value=31)))
def test_total_score_rejects_exam_below_and_above_range(value):
    args = (0, 0, 0, 0, value)
    with pytest.raises(ValueError):
        calc.total_score(*args)
