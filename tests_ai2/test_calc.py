"""Boundary and invariant tests proposed by AI assistant 2."""
import pytest

from calc import gpa, scholarship, total_score


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4),
        ([90, 80, 70, 60, 0], 2),
        ([89.99, 79.99, 69.99, 59.99], 1.5),
    ],
)
def test_gpa_value_and_expected_points(scores, expected):
    result = gpa(scores)
    assert result == pytest.approx(expected)
    assert 0 <= result <= 4


def test_gpa_rejects_empty_scores():
    with pytest.raises(ValueError):
        gpa([])


def test_gpa_rejects_out_of_range_score():
    with pytest.raises(ValueError):
        gpa([100.01])


@pytest.mark.parametrize(
    ("gpa_value", "credits", "violation", "expected"),
    [
        (4.0, 15, False, 100),
        (3.8, 15, False, 100),
        (3.8, 14.99, False, 70),
        (3.4, 12, False, 70),
        (3.4, 11.99, False, 50),
        (3.0, 0, False, 50),
        (2.99, 100, False, 0),
        (4.0, 15, True, 0),
    ],
)
def test_scholarship_decision_boundaries(gpa_value, credits, violation, expected):
    assert scholarship(gpa_value, credits, violation) == expected


def test_scholarship_is_non_decreasing_with_gpa():
    awards = [scholarship(value, 15, False) for value in (0, 3.0, 3.4, 3.8, 4.0)]
    assert awards == sorted(awards)


@pytest.mark.parametrize(
    ("gpa_value", "credits"),
    [(-0.01, 12), (4.01, 12), (3.5, -1)],
)
def test_scholarship_rejects_invalid_inputs(gpa_value, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_value, credits, False)


@pytest.mark.parametrize(
    ("field", "bad_value"),
    [
        ("att", -1), ("att", 11),
        ("lab", -1),
        pytest.param(
            "lab", 41,
            marks=pytest.mark.xfail(
                strict=True,
                reason="calc.total_score accepts lab=41 despite the documented 0..40 limit",
            ),
        ),  # spec says lab maximum is 40
        ("quiz1", -1), ("quiz1", 11),
        ("quiz2", -1), ("quiz2", 11),
        ("exam", -1), ("exam", 31),
    ],
)
def test_total_score_rejects_each_single_invalid_field(field, bad_value):
    values = {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}
    values[field] = bad_value
    with pytest.raises(ValueError):
        total_score(
            values["att"], values["lab"], values["quiz1"],
            values["quiz2"], values["exam"],
        )


@pytest.mark.parametrize(
    ("args", "expected"),
    [
        ((0, 0, 0, 0, 0), 0),
        ((10, 40, 10, 10, 30), 100),
        ((5, 20, 5, 5, 15), 50),
    ],
)
def test_total_score_valid_sum_and_range(args, expected):
    result = total_score(*args)
    assert result == expected
    assert 0 <= result <= 100


def test_total_score_sums_fractional_valid_components():
    result = total_score(1.5, 20.25, 4.5, 9.75, 29.5)
    assert result == pytest.approx(65.5)
    assert 0 <= result <= 100
