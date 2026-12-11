# AI туслах 1

- Нэр: ChatGPT Codex
- Загвар: `gpt-6-luna`
- Огноо: 2026-12-11

## Эхний prompt

> In this workspace, read calc.py ONLY for its docstring/specification; ignore implementation body because the assignment says docstring is the oracle and hidden bug must be tested. Produce a small, concrete pytest test file content for tests_ai1/test_calc.py with parametrized boundary tests for letter_grade, empty GPA, scholarship decisions, and total_score component boundaries. Validate each total_score component's documented lower and upper limits while keeping the other components valid. Critically, consider lab=41 according to docstring 0..40, and do NOT incorrectly expect ValueError for valid inputs. Include short prompt-following rationale.

## Хамралтын давталт 2

Baseline `term-missing` дутуу мөр: `calc.py:42`, хоосон биш GPA-ийн `sum(...)/len(scores)` тооцоолол.

> Baseline pytest coverage reports calc.py missing line 42, the non-empty GPA calculation. Suggest compact pytest tests that exercise meaningful non-empty GPA input and cover this line, using only docstring spec. Return code and a brief iteration rationale.

AI-ийн санал болгосон код (tests_ai1/test_calc.py-д нэмсэн):

```python
@pytest.mark.parametrize(
    ("scores", "expected"),
    [([95], 4.0), ([85, 75, 65, 55], 1.5)],
)
def test_gpa_non_empty_scores(scores, expected):
    assert gpa(scores) == expected
```

Rationale: нэг дүн болон дөрвөн өөр үсгэн дүнгийн голчийг шалгаж, дутуу мөрийг ажиллуулна.
