from src.app import is_valid_phone_number


def test_is_valid_phone_number():
    assert is_valid_phone_number("(555) 123 4567") is True
    assert is_valid_phone_number("555-123-4567") is True
    assert is_valid_phone_number("5551234567") is True
    assert is_valid_phone_number("+1 (555) 123 4567") is True
    assert is_valid_phone_number("+90 555 123 45 67") is True
    assert is_valid_phone_number("+44 20 1234 5678") is True
    assert is_valid_phone_number("555-123-456") is False
    assert is_valid_phone_number("1234567890123456") is False

