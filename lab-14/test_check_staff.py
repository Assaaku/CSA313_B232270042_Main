"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import check_uniqueness


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

# TODO: U2 болон бусад 5 хэмжүүрийн тестүүд

from check_staff import (
    check_completeness,
    check_validity,
    check_consistency,
    check_accuracy,
    check_timeliness,
    k_anonymity,
)


def codes(found):
    return {reason.split()[0] for _, reason in found}


def test_u2_conflicting_identity():
    assert codes(check_uniqueness(
        rows_of(row(), row(firstname="Дорж"))
    )) == {"U2"}


def test_completeness_missing_values():
    assert codes(check_completeness(
        rows_of(row(email="", room="мэдээлэл байхгvй"))
    )) == {"C1", "C2"}


def test_completeness_clean():
    assert check_completeness(
        rows_of(row(ext_phone="", room=""))
    ) == []


def test_validity_invalid_values():
    bad = row(
        staff_id="10001",
        email="a@b.com; c@b.com",
        ext_phone="123",
        room="304A",
        hire_date="2026-09-02",
        updated_at="2026-02-30",
    )

    assert codes(check_validity(rows_of(bad))) == {
        "V1", "V2", "V3", "V4", "V5", "V6"
    }


def test_validity_clean_boundary():
    assert check_validity(rows_of(row(
        room="304а",
        ext_phone="0123",
        hire_date="2026-09-01"
    ))) == []


def test_validity_skip_missing():
    assert check_validity(
        rows_of(row(email="", ext_phone="0", room="-"))
    ) == []


def test_consistency_invalid_values():
    bad = row(
        firstname="Бoлд",
        lastname=" Бат",
        education="MSc",
        job_title="Unknown"
    )

    assert codes(check_consistency(rows_of(bad))) == {
        "S1", "S2", "S3"
    }


def test_consistency_clean():
    assert check_consistency(
        rows_of(row(firstname="Бат-Болд"))
    ) == []


def test_accuracy_invalid_values():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert codes(check_accuracy(
        rows_of(
            row(unit_id="U99"),
            row(unit_name="Буруу нэр")
        ),
        units
    )) == {"A1", "A2"}


def test_accuracy_clean():
    units = {"U01": "Компьютерийн ухааны тэнхим"}

    assert check_accuracy(rows_of(row()), units) == []


def test_timeliness_stale():
    assert codes(check_timeliness(
        rows_of(row(updated_at="2024-08-31"))
    )) == {"T1"}


def test_timeliness_boundary():
    assert check_timeliness(
        rows_of(row(updated_at="2024-09-01"))
    ) == []


def test_timeliness_recent():
    assert check_timeliness(
        rows_of(row(updated_at="2026-09-01"))
    ) == []


def test_k_anonymity_unique():
    assert k_anonymity(
        rows_of(row(), row(education="Доктор"))
    ) == [2, 3]


def test_k_anonymity_shared():
    assert k_anonymity(
        rows_of(row(), row(staff_id="S10002"))
    ) == []
