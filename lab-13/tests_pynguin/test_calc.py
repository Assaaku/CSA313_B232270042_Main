#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_18 = calc_.gpa(scores=(60,))
    assert var_18 == pytest.approx(1.0, abs=0.01, rel=0.01)


def test_1():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=[])
    assert var_0 == 0


def test_2():
    var_13 = calc_.letter_grade(score=3.8)
    assert var_13 == "F"


def test_3():
    var_0 = list
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=80, credits=var_0, has_violation=b"b\xc0\x0e\xaa\xad\xe7"
        )


def test_4():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_5():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\xbbk-\x7f4\x0f\xc9\xb8\x1c")


def test_6():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"X\xb5\xa0_n\x87%|t\xcdFIj\xf0\x91\xb9")


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores={False, -4119})


def test_8():
    var_18 = calc_.gpa(scores=(60,))
    assert var_18 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_18, lab=var_18, quiz1=var_18, quiz2=var_18, exam=var_18
    )
    assert var_23 == pytest.approx(5.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-264.51,
            credits=b"nTGu\xceuG\xe3\x11X2\xf4\xee\x0c\x1c\xc8",
            has_violation=var_23,
        )


def test_9():
    var_18 = calc_.gpa(scores=(60,))
    assert var_18 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_18, lab=var_18, quiz1=var_18, quiz2=var_18, exam=var_18
    )
    assert var_23 == pytest.approx(5.0, abs=0.01, rel=0.01)


def test_10():
    var_13 = calc_.letter_grade(score=3.8)
    assert var_13 == "F"
    var_19 = bool
    with pytest.raises(ValueError):
        calc_.total_score(att=-142, lab=var_19, quiz1=var_19, quiz2=var_19, exam=var_19)


def test_11():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=1256, has_violation=set())
    assert var_0 == 70
    var_13 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(att=2314, lab=var_0, quiz1=False, quiz2=var_13, exam=var_13)


def test_12():
    var_18 = calc_.gpa(scores=(60,))
    assert var_18 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_18, lab=var_18, quiz1=-2560.59, quiz2=var_18, exam=var_18
        )


def test_13():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"\x12d\x83`\xcc")


def test_14():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=False, credits=-668.17, has_violation=b"<\x12\xf6+\xde\xb6\xb8\xa1"
        )


def test_15():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=b"\x86")
    assert var_0 == 0
    var_11 = calc_.total_score(
        att=var_0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=False
    )
    assert var_11 == 0


def test_16():
    var_0 = calc_.scholarship(gpa_val=False, credits=False, has_violation=[])
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=-2211.95,
            quiz1=1215,
            quiz2=var_0,
            exam=b"\x08d\xc5\x9b\xf6\x8d\xd3w#\xe58<\r\xc3\xf9u\x1dy\x01",
        )


def test_17():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=1256, has_violation=set())
    assert var_0 == 70


@pytest.mark.xfail(strict=True)
def test_18():
    var_18 = calc_.gpa(scores=[2, False, 73.32])
    assert var_18 == pytest.approx(0.6666666666666666, abs=0.01, rel=0.01)
    calc_.total_score(
        att=b'I\n\x8a\x02|L\xab:I\x0e\xc3\t&;\x17"',
        lab=[],
        quiz1=var_18,
        quiz2=var_18,
        exam=None,
    )


def test_19():
    var_0 = calc_.scholarship(gpa_val=3.4, credits=1256, has_violation=set())
    assert var_0 == 70
    var_13 = calc_.gpa
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1=None, quiz2=var_13, exam=var_0)


def test_20():
    var_0 = calc_.scholarship(gpa_val=3.0, credits=2552, has_violation={})
    assert var_0 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=3.4, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0)


def test_21():
    var_18 = calc_.gpa(scores=(60,))
    assert var_18 == pytest.approx(1.0, abs=0.01, rel=0.01)
    var_23 = calc_.total_score(
        att=var_18, lab=var_18, quiz1=var_18, quiz2=var_18, exam=var_18
    )
    assert var_23 == pytest.approx(5.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_18, lab=False, quiz1=var_18, quiz2=6789, exam={})


def test_22():
    var_18 = calc_.gpa(scores=(60,))
    assert var_18 == pytest.approx(1.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=3, lab=var_18, quiz1=var_18, quiz2=True, exam=1020)


def test_23():
    var_0 = calc_.scholarship(gpa_val=True, credits=140.12, has_violation=None)
    assert var_0 == 0
    var_32 = calc_.total_score(att=0, lab=var_0, quiz1=var_0, quiz2=var_0, exam=var_0)
    assert var_32 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_32, lab=var_0, quiz1=False, quiz2=-4720.22, exam=False
        )


def test_24():
    var_0 = calc_.scholarship(gpa_val=True, credits=140.12, has_violation=None)
    assert var_0 == 0
    var_38 = calc_.scholarship(gpa_val=4, credits=var_0, has_violation=None)
    assert var_38 == 50


def test_25():
    var_0 = calc_.scholarship(gpa_val=True, credits=140.12, has_violation=None)
    assert var_0 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_0, quiz1=var_0, quiz2=var_0, exam=-3003)


def test_26():
    var_0 = 1064
    var_38 = calc_.scholarship(gpa_val=4, credits=var_0, has_violation=None)
    assert var_38 == 100
    var_44 = complex
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0,
            lab=var_44,
            quiz1={
                "Дүнгүй голч бодох боломжгүй": 15,
                "F": "@+d\\\x0bP@\r",
                "Лаб 0-40 хооронд": -1034.7,
            },
            quiz2=var_38,
            exam=False,
        )
