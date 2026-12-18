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
