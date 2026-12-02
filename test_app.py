import pytest

from app import is_strong_password


@pytest.mark.parametrize(
    "password",
    [
        "Violet!9Mango",
    ],
)
def test_is_strong_password_accepts_valid_password(password):
    assert is_strong_password(password)


@pytest.mark.parametrize(
    "password",
    [
        "Violet9Mango",
        "Violet!9 Mango",
        "Abcdef1!x",
        "A1!23456z",
        "Aqwe1!xyz",
    ],
)
def test_is_strong_password_rejects_invalid_password(password):
    assert not is_strong_password(password)
