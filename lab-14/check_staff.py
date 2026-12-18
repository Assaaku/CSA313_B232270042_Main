#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
import unicodedata
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]



REQUIRED = (
    "staff_id", "lastname", "firstname", "unit_id", "unit_name",
    "job_title", "education", "email", "hire_date", "updated_at"
)
OPTIONAL = ("ext_phone", "room")

TITLES = {
    "Профессор", "Дэд профессор", "Ахлах багш", "Багш",
    "Туслах багш", "Мэргэжилтэн", "Ахлах мэргэжилтэн",
    "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"
}

EDUCATION = {"Бакалавр", "Магистр", "Доктор"}

EMAIL_PATTERN = r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+"


def missing(value):
    normalized = value.strip().casefold().replace("v", "ү")
    return normalized in {"", "-", "0", "мэдээлэл байхгүй"}


def cyrillic_letter(c):
    return c.isalpha() and unicodedata.name(c, "").startswith("CYRILLIC")


def valid_name(value):
    return all(c == "-" or cyrillic_letter(c) for c in value)


def parse_date(value):
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        try:
            return date.fromisoformat(value)
        except ValueError:
            pass
    return None


def check_uniqueness(rows):
    found, seen, identities = [], set(), {}

    for n, r in rows:
        key = tuple(r.values())

        if key in seen:
            found.append((n, "U1 exact duplicate"))

        seen.add(key)

        sid = r["staff_id"]
        identity = (r["lastname"], r["firstname"])

        if not any(missing(v) for v in (sid, *identity)):
            if sid in identities and identities[sid] != identity:
                found.append((n, "U2 staff_id conflict"))
            else:
                identities[sid] = identity

    return found


def check_completeness(rows):
    found = []

    for n, r in rows:
        for field in REQUIRED:
            if missing(r[field]):
                found.append((n, f"C1 {field}"))

        for field in OPTIONAL:
            if r[field] != "" and missing(r[field]):
                found.append((n, f"C2 {field}"))

    return found


def check_validity(rows):
    found = []

    for n, r in rows:
        for field, rule, pattern in (
            ("staff_id", "V1", r"S[0-9]{5}"),
            ("email", "V2", EMAIL_PATTERN),
            ("ext_phone", "V3", r"[0-9]{4}"),
        ):
            if not missing(r[field]) and not re.fullmatch(pattern, r[field]):
                found.append((n, f"{rule} {field}"))

        room = r["room"]

        if not missing(room):
            valid = bool(re.fullmatch(r"[0-9]{3}", room)) or (
                len(room) == 4
                and bool(re.fullmatch(r"[0-9]{3}", room[:3]))
                and room[3].islower()
                and cyrillic_letter(room[3])
            )

            if not valid:
                found.append((n, "V4 room"))

        for field, rule in (
            ("hire_date", "V5"),
            ("updated_at", "V6"),
        ):
            if not missing(r[field]):
                d = parse_date(r[field])

                if d is None or (field == "hire_date" and d > AS_OF):
                    found.append((n, f"{rule} {field}"))

    return found


def check_consistency(rows):
    found = []

    for n, r in rows:
        for field in ("lastname", "firstname"):
            if not missing(r[field]) and not valid_name(r[field]):
                found.append((n, f"S1 {field}"))

        for field, rule, allowed in (
            ("job_title", "S2", TITLES),
            ("education", "S3", EDUCATION),
        ):
            if not missing(r[field]) and r[field] not in allowed:
                found.append((n, f"{rule} {field}"))

    return found


def check_accuracy(rows, units):
    found = []

    for n, r in rows:
        uid = r["unit_id"]

        if not missing(uid):
            if uid not in units:
                found.append((n, "A1 unknown unit_id"))
            elif not missing(r["unit_name"]) and r["unit_name"] != units[uid]:
                found.append((n, "A2 unit_name mismatch"))

    return found


def check_timeliness(rows):
    found = []

    for n, r in rows:
        d = parse_date(r["updated_at"])

        if d is not None and d < date(2024, 9, 1):
            found.append((n, "T1 stale updated_at"))

    return found


def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    keys = [(n, tuple(r[f] for f in qi)) for n, r in rows]
    counts = Counter(key for _, key in keys)

    return [n for n, key in keys if counts[key] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
