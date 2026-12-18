import csv
import re
import sys
from collections import defaultdict

FIELDS = ["name", "email", "age", "country", "role"]


def check(path):
    issues = []
    emails = defaultdict(list)

    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        rows = list(reader)

        if reader.fieldnames != FIELDS:
            issues.append("Header: invalid columns")

    if len(rows) != 20:
        issues.append(f"Row count: {len(rows)}, expected 20")

    for n, row in enumerate(rows, start=2):
        for field in FIELDS:
            if not (row.get(field) or "").strip():
                issues.append(f"Row {n}: empty {field}")

        email = (row.get("email") or "").strip()

        if email:
            emails[email.casefold()].append(n)

            if not re.fullmatch(r"[^@\s,;]+@[^@\s,;.]+(?:\.[^@\s,;.]+)+", email):
                issues.append(f"Row {n}: invalid email {email}")

        age = (row.get("age") or "").strip()

        if age:
            try:
                if not 0 < int(age) < 120:
                    issues.append(f"Row {n}: age={age} outside range")
            except ValueError:
                issues.append(f"Row {n}: invalid age={age}")

    for email, row_numbers in emails.items():
        if len(row_numbers) > 1:
            issues.append(f"Rows {row_numbers}: duplicate email {email}")

    for issue in issues:
        print(issue)

    print(f"Rows checked: {len(rows)}")
    print(f"Issues: {len(issues)}")

    return len(issues)


if __name__ == "__main__":
    sys.exit(1 if check(sys.argv[1]) else 0)
