# AI туслах 2

- Нэр: ChatGPT
- Загвар: `gpt-5.6-luna`
- Огноо: 2026-12-11

## Эхний prompt

> Independently read calc.py ONLY for its docstring/specification, ignore implementation body (docstring is oracle). Propose pytest tests for tests_ai2/test_calc.py, emphasizing GPA value/range, scholarship output/monotonic or decision boundaries, and total_score valid sum plus per-field invalid-input ValueError contracts. Every total_score bad-input check must make exactly one field outside spec bounds with all other fields in-range; include both sides, especially lab=41. Return a concrete code file suggestion and brief approach.

## Хамралтын давталт 2

Baseline `term-missing`: дутуу мөр алга, Line 100%, Branch 100%. Coverage-ийн үлдсэн gap байхгүй тул итгэмжлэлийг сайжруулах нэмэлт, спецификацид нийцсэн тест санал болгохыг хүссэн.

> Baseline term-missing reports no missing calc.py lines (100% line and branch coverage). State that there is no coverage gap. Suggest one compact additional pytest test that checks a useful documented behavior more directly, such as fractional valid total_score inputs, without changing calc.py. Return code and rationale.

AI-ийн санал болгосон код (tests_ai2/test_calc.py-д нэмсэн):

```python
def test_total_score_sums_fractional_valid_components():
    result = total_score(1.5, 20.25, 4.5, 9.75, 29.5)
    assert result == pytest.approx(65.5)
    assert 0 <= result <= 100
```

Rationale: бүхэл тоон хилийн жишээнээс гадна хүчинтэй fractional оноонуудыг нэмэх шинж шалгана; coverage аль хэдийн бүрэн тул coverage-ийн тоо өсөхгүй байж болно.
