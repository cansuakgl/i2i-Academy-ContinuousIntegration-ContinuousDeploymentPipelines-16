import re


def is_valid_phone_number(phone_number):
    if not isinstance(phone_number, str):
        return False

    normalized = phone_number.strip()

    if not re.fullmatch(r"\+?[\d\s().-]+", normalized):
        return False

    if normalized.count("+") > 1 or ("+" in normalized and not normalized.startswith("+")):
        return False

    digits_only = "".join(char for char in normalized if char.isdigit())
    return 10 <= len(digits_only) <= 15
