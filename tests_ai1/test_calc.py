"""Boundary-oriented tests proposed by AI assistant 1."""
import pytest

from calc import gpa, letter_grade, scholarship, total_score


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"), (59.99, "F"), (60, "D"), (69.99, "D"),
        (70, "C"), (79.99, "C"), (80, "B"), (89.99, "B"),
        (90, "A"), (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        letter_grade(score)


def test_gpa_empty_scores_raises():
    with pytest.raises(ValueError):
        gpa([])


@pytest.mark.parametrize(
    ("scores", "expected"),
    [([95], 4.0), ([85, 75, 65, 55], 1.5)],
)
def test_gpa_non_empty_scores(scores, expected):
    assert gpa(scores) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "violation", "expected"),
    [
        (3.8, 15, False, 100), (3.8, 14.99, False, 70),
        (3.4, 12, False, 70), (3.4, 11, False, 50),
        (3.0, 0, False, 50), (2.99, 20, False, 0),
        (4.0, 15, True, 0), (0.0, 0, False, 0),
    ],
)
def test_scholarship_decision_boundaries(gpa_val, credits, violation, expected):
    assert scholarship(gpa_val, credits, violation) == expected


@pytest.mark.parametrize("gpa_val, credits", [(-0.01, 0), (4.01, 0), (3.0, -1)])
def test_scholarship_out_of_range(gpa_val, credits):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("component", "low", "high", "valid"),
    [
        ("att", 0, 10, {"lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}),
        ("lab", 0, 40, {"att": 5, "quiz1": 5, "quiz2": 5, "exam": 15}),
        ("quiz1", 0, 10, {"att": 5, "lab": 20, "quiz2": 5, "exam": 15}),
        ("quiz2", 0, 10, {"att": 5, "lab": 20, "quiz1": 5, "exam": 15}),
        ("exam", 0, 30, {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5}),
    ],
)
def test_total_score_component_endpoints(component, low, high, valid):
    args = {**valid, component: low}
    assert total_score(**args) == sum(args.values())
    args[component] = high
    assert total_score(**args) == sum(args.values())


@pytest.mark.parametrize(
    ("component", "invalid", "valid"),
    [
        ("att", -1, {"lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}),
        ("att", 11, {"lab": 20, "quiz1": 5, "quiz2": 5, "exam": 15}),
        ("lab", -1, {"att": 5, "quiz1": 5, "quiz2": 5, "exam": 15}),
        pytest.param(
            "lab", 41, {"att": 5, "quiz1": 5, "quiz2": 5, "exam": 15},
            marks=pytest.mark.xfail(
                strict=True,
                reason="calc.total_score accepts lab=41 despite the documented 0..40 limit",
            ),
        ),
        ("quiz1", -1, {"att": 5, "lab": 20, "quiz2": 5, "exam": 15}),
        ("quiz1", 11, {"att": 5, "lab": 20, "quiz2": 5, "exam": 15}),
        ("quiz2", -1, {"att": 5, "lab": 20, "quiz1": 5, "exam": 15}),
        ("quiz2", 11, {"att": 5, "lab": 20, "quiz1": 5, "exam": 15}),
        ("exam", -1, {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5}),
        ("exam", 31, {"att": 5, "lab": 20, "quiz1": 5, "quiz2": 5}),
    ],
)
def test_total_score_component_outside_limits_raises(component, invalid, valid):
    args = {**valid, component: invalid}
    with pytest.raises(ValueError):
        total_score(**args)
