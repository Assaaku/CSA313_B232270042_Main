# Ажил 2 — AI нэгжийн тест
Огноо: 2026-12-18

AI: Claude Sonnet 5.5

## Code-only prompt
Write pytest tests for the following Python implementation.
No external specification is available. Base your expectations on the code.
Return only runnable Python test code.

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True

def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"


## AI output
```python
import pytest
from validators import is_valid_email, password_strength


# ---------- is_valid_email ----------

@pytest.mark.parametrize("email", [
    "user@example.com",
    "a@b",
    "first.last@domain.org",
    "user+tag@example.co.uk",
])
def test_valid_emails(email):
    assert is_valid_email(email) is True


def test_email_missing_at_symbol():
    assert is_valid_email("userexample.com") is False


def test_empty_email():
    assert is_valid_email("") is False


def test_email_ending_with_test_com_rejected():
    assert is_valid_email("user@test.com") is False


def test_email_test_com_subdomain_not_rejected():
    # endswith("@test.com") only matches the exact domain
    assert is_valid_email("user@mail.test.com") is True


def test_email_test_com_is_case_sensitive():
    # Code does not normalise case
    assert is_valid_email("user@TEST.COM") is True


def test_email_with_only_at_symbol_is_accepted():
    # Code only checks for presence of "@"
    assert is_valid_email("@") is True


def test_email_with_multiple_at_symbols_is_accepted():
    assert is_valid_email("a@@b.com") is True


def test_email_with_whitespace_is_accepted():
    assert is_valid_email(" user@example.com ") is True


# ---------- password_strength ----------

@pytest.mark.parametrize("pw", ["", "a", "abc123", "1234567", "Abc1234"])
def test_short_passwords_are_weak(pw):
    assert password_strength(pw) == "weak"


def test_length_boundary_seven_is_weak():
    assert password_strength("abcde12") == "weak"


def test_length_boundary_eight_is_not_weak():
    assert password_strength("abcdefg1") == "strong"


@pytest.mark.parametrize("pw", ["abcdefgh", "ABCDEFGH", "AbCdEfGh"])
def test_letters_only_is_medium(pw):
    assert password_strength(pw) == "medium"


def test_digits_only_is_medium():
    assert password_strength("12345678") == "medium"


@pytest.mark.parametrize("pw", ["abcd1234", "Passw0rdX", "1234abcd", "A1b2C3d4"])
def test_letters_and_digits_is_strong(pw):
    assert password_strength(pw) == "strong"


def test_symbols_only_long_password_is_medium():
    # Neither digit nor alpha present
    assert password_strength("!@#$%^&*") == "medium"


def test_symbols_and_digits_without_letters_is_medium():
    assert password_strength("!@#$1234") == "medium"


def test_symbols_and_letters_without_digits_is_medium():
    assert password_strength("!@#$abcd") == "medium"


def test_whitespace_counts_toward_length():
    assert password_strength("        ") == "medium"


def test_unicode_letters_count_as_alpha():
    assert password_strength("пароль12") == "strong"


def test_return_values_are_only_known_labels():
    for pw in ["", "abc", "abcdefgh", "abcd1234", "!@#$%^&*"]:
        assert password_strength(pw) in {"weak", "medium", "strong"}
```

## Specification-based generation
AI: ChatGPT (GPT-6.2)
Огноо: 2026-12-18

Prompt: validators.py-ийн бүрэн спецификаци болон кодыг ашиглан pytest тест бич. Код зөрсөн бол спецификацийг баримтал.
```python
"""
Лаб 14, Ажил 2-ын бай модуль.

СПЕЦИФИКАЦИ (бизнесийн шаардлага):
  is_valid_email(email):
    1. '@' тэмдэгт яг НЭГ байх ёстой.
    2. '@'-ийн ДАРААХ хэсэгт дор хаяж нэг '.' байх ёстой (домэйн: b.co г.м).
    3. '@'-ийн өмнөх хэсэг хоосон биш байх ёстой.
    4. test.com домэйныг (дотоод тестийн домэйн тул) хүлээж авахгүй.
    Бүгд биелвэл True, эс бөгөөс False.

  password_strength(pw):
    'weak'   — урт < 8
    'medium' — урт >= 8, гэхдээ тоо ЭСВЭЛ үсэг дутуу
    'strong' — урт >= 8, дор хаяж нэг тоо БА нэг үсэгтэй

АНХААР: Хэрэгжүүлэлт спецификациас зөрсөн байж болно —
AI-гаар тест бичүүлээд аль нь буруугаа олох нь таны ажил.
"""


def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

## AI output
```python
import pytest

from validators import is_valid_email, password_strength


@pytest.mark.parametrize(
    "email, expected",
    [
        ("a@b.co", True),
        ("student@example.edu", True),
        ("a.example.com", False),
        ("a@@b.com", False),
        ("a@localhost", False),
        ("@b.com", False),
        ("a.b@localhost", False),
        ("a@test.com", False),
        ("A@TEST.COM", False),
        ("a@.com", True),
        ("a@sub.test.com", True),
        ("", False),
    ],
    ids=[
        "valid-short",
        "valid-regular",
        "missing-at",
        "multiple-at",
        "missing-domain-dot",
        "empty-local",
        "dot-before-at",
        "blocked-domain",
        "blocked-domain-uppercase",
        "dot-only-prefix",
        "subdomain",
        "empty-email",
    ],
)
def test_email(email, expected):
    assert is_valid_email(email) is expected


@pytest.mark.parametrize(
    "password, expected",
    [
        ("", "weak"),
        ("Abc1234", "weak"),
        ("Abc12345", "strong"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("!!!!!!!!", "medium"),
        ("abc!!!12", "strong"),
        ("abcdefghi", "medium"),
    ],
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected
```
