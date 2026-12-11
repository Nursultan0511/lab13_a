#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_27 = calc_.letter_grade(score=True)
    assert var_27 == "F"


def test_1():
    var_28 = calc_.gpa(scores=(3.8,))
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_38 = calc_.scholarship(
        gpa_val=var_28, credits=var_28, has_violation=[True, -3559, 1349.86]
    )
    assert var_38 == 0


def test_2():
    var_28 = calc_.gpa(scores=b".G")
    assert var_28 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_38 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation=None)
    assert var_38 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-575.33,
            credits=[-1497.43],
            has_violation=complex(-926.17816, 1235.6644956),
        )


def test_3():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"t\x11~\xcf\x81U\xa9\xbb\x15\xb0")


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=())


def test_5():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1358)


def test_6():
    var_28 = calc_.gpa(scores=(3.8,))
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_7():
    var_41 = lambda *args, **kwargs: [1105]
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=2360, credits=True, has_violation=var_41)


def test_8():
    var_28 = calc_.gpa(scores=[True])
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_49 = calc_.total_score(
        att=var_28, lab=False, quiz1=var_28, quiz2=var_28, exam=var_28
    )
    assert var_49 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_9():
    var_0 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1017.93, lab=b"\x80\x16eC\xd1", quiz1=None, quiz2=2679.63, exam=var_0
        )


def test_10():
    var_28 = calc_.gpa(scores=(3.8,))
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_30 = dict
    with pytest.raises(ValueError):
        calc_.total_score(att=1939, lab=(2,), quiz1=1973.33, quiz2=set(), exam=var_30)


def test_11():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"X\xfc")


def test_12():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=True,
            credits=-3046.32,
            has_violation=(1889, -1057.63, "A F Шалгалт 0-30 хооронд"),
        )


def test_13():
    var_28 = calc_.gpa(scores=(3.8,))
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_38 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation=var_28)
    assert var_38 == 0


def test_14():
    var_28 = calc_.gpa(scores=b".G")
    assert var_28 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_38 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation={})
    assert var_38 == 0


def test_15():
    var_28 = calc_.gpa(scores=(3.8,))
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28, lab=var_28, quiz1=-2325.28, quiz2=var_28, exam=var_28
        )


def test_16():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"$@X@\xae\xe2\x85BfU\xb9\x1c\x86\xf7\x8fs\xaf\xf9c")


def test_17():
    var_38 = calc_.total_score
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=-114, quiz1=var_38, quiz2=var_38, exam=var_38)


def test_18():
    var_28 = calc_.gpa(scores=b".G")
    assert var_28 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_38 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation={})
    assert var_38 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28,
            lab=1127.25,
            quiz1=var_38,
            quiz2={"Оноо 0-100 хооронд байх ёстой: ": -3183.27, "F": -2248},
            exam=var_28,
        )


def test_19():
    var_28 = calc_.gpa(scores=b"Z")
    assert var_28 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_49 = calc_.total_score(
        att=var_28, lab=var_28, quiz1=var_28, quiz2=var_28, exam=var_28
    )
    assert var_49 == pytest.approx(20.0, abs=0.01, rel=0.01)


def test_20():
    var_28 = calc_.gpa(scores=(3.8,))
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_38 = calc_.scholarship(
        gpa_val=var_28, credits=var_28, has_violation=[True, -3559, 1349.86]
    )
    assert var_38 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_28, lab=var_38, quiz1=55, quiz2=var_28, exam=var_38)


def test_21():
    var_28 = calc_.gpa(scores=[True])
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=3.4, lab=var_28, quiz1=var_28, quiz2=70, exam=-1)


def test_22():
    var_28 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_28, lab=var_28, quiz1=var_28, quiz2=False, exam=-4518)


def test_23():
    var_28 = calc_.gpa(scores=b"Z")
    assert var_28 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_86 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation=None)
    assert var_86 == 50


def test_24():
    var_28 = calc_.gpa(scores=[True])
    assert var_28 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_81 = int
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28, lab=var_28, quiz1=var_28, quiz2=-1648.62, exam=var_81
        )


def test_25():
    var_28 = calc_.gpa(scores=b"Z")
    assert var_28 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_49 = calc_.total_score(
        att=var_28, lab=var_28, quiz1=var_28, quiz2=var_28, exam=var_28
    )
    assert var_49 == pytest.approx(20.0, abs=0.01, rel=0.01)
    var_91 = calc_.scholarship(gpa_val=var_28, credits=var_49, has_violation=0)
    assert var_91 == 100


def test_26():
    var_28 = calc_.gpa(scores=b"Z")
    assert var_28 == pytest.approx(4.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_28, lab=var_28, quiz1=var_28, quiz2=var_28, exam=459.75
        )


@pytest.mark.xfail(strict=True)
def test_27():
    var_28 = calc_.gpa(scores=b"Z")
    assert var_28 == pytest.approx(4.0, abs=0.01, rel=0.01)
    var_49 = calc_.total_score(
        att=var_28, lab=False, quiz1=var_28, quiz2=False, exam=var_28
    )
    assert var_49 == pytest.approx(12.0, abs=0.01, rel=0.01)
    var_89 = calc_.scholarship(gpa_val=var_28, credits=var_28, has_violation=False)
    assert var_89 == 50
    var_91 = calc_.scholarship(gpa_val=var_28, credits=var_49, has_violation=0)
    assert var_91 == 70
    var_92 = lambda *args, **kwargs: False
    calc_.total_score(
        att="RgtC-=",
        lab=var_28,
        quiz1=None,
        quiz2=var_92,
        exam={
            "Лаб 0-40 хооронд": 1600,
            "Сорил 0-10 хооронд": 3,
            "Оноо 0-100 хооронд байх ёстой: ": 3,
        },
    )
