# lab13_a

## Хэсэг A — Pynguin (хайлтад суурилсан үүсгэлт)

Pynguin-ийг `PYNGUIN_DANGER_AWARE=1`, `--maximum-search-time 60` тохиргоотой ажиллуулсан. Үүсгэсэн `tests_pynguin/test_calc.py` дахь тестүүд pytest-ээр шалгахад **28 тест** цугларч, **27 passed, 1 xfailed** болов. Хамралт: **Line 39/39 = 100.0%, Branch 30/30 = 100.0%** (`covpct.py`-ийн гаралт).

### Үүссэн тестээс ажигласан нь

- `test_19` (мөн `test_25`) `gpa(b"Z") == 4.0` гэж олсны дараа `total_score(4, 4, 4, 4, 4) == 20.0` гэж assert хийдэг. Энэ нь оролт ба одоогийн гаралтын тодорхой хосыг regression маягаар хадгалж байна.
- `test_25` мөн уг оноогоор `scholarship(gpa_val=4.0, credits=20, has_violation=0) == 100` гэж шалгана. Хүний бичсэн тестээс ялгаатай нь Pynguin утгын утга учрыг тайлбарлахгүй, санамсаргүй/хачирхалтай оролтууд (жишээ нь `bytes`, `bool`) болон олон функц дамжсан урт тохиолдлуудыг үүсгэдэг. Assertion нь одоогийн зан үйлийг тэмдэглэх тул код буруу бол буруу хариуг ч баталгаажуулж мэднэ.

`test_27` дээр Pynguin `@pytest.mark.xfail(strict=True)` тавьсан. `--runxfail`-аар дахин ажиллуулахад `att="RgtC-="` утгатай үед `att < 0` харьцуулалт `TypeError: '<' not supported between instances of 'str' and 'int'` гаргасан. Иймд xfail нь хүлээгдсэн алдаатай тестийн гүйцэтгэлийг тэмдэглэсэн болохоос, далд алдааг илрүүлсэн гэсэн үг биш.

### Далд алдаа ба хамралтын утга

Pynguin далд алдааг **илрүүлээгүй**. Спецификацид лабораторийн оноо 0–40 гэж заасан ч үүссэн тестүүдийн аль нь ч `lab=41`-ийг шалгаж, энэ оролтыг няцаах ёстой гэж assert хийгээгүй; тиймээс одоогийн буруу хязгаарыг зөв гэж баталгаажуулсан assertion энэ run-д алга. 100% хамралт гэдэг нь мөр, салаа бүр гүйцэтгэгдсэн гэсэн үг бөгөөд зөв oracle эсвэл алдааг олсон гэсэн баталгаа биш.

### Нотолгоо

- Pynguin-ийн бүтэн гаралт: `results/pynguin-run.txt`
- Pytest ба `term-missing` хамралт: `results/pytest-pynguin.txt`
- Хамралтын JSON: `results/cov-pynguin.json`
- Line/Branch тооцоолол: `venv/bin/python covpct.py results/cov-pynguin.json`
- Xfail-ийн `TypeError`-ийг гаргасан traceback: `results/pynguin-xfail-cause.txt`
