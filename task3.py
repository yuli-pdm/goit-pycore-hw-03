"""
Task 3.
Normalize phone numbers to international format for SMS distribution.
"""

import re
from typing import List


def normalize_phone(phone_number: str) -> str:
    """
    Normalize a phone number to international format.

    Removes all characters except digits and '+'.
    Adds '+38' country code if it is missing.

    Args:
        phone_number (str): Phone number in any format.

    Returns:
        str: Normalized phone number.
    """
    # Remove all characters except digits and '+'
    cleaned = re.sub(r"[^\d+]", "", phone_number)

    # If the number already starts with '+', assume country code exists
    if cleaned.startswith("+"):
        return cleaned

    # If number starts with '380', add '+'
    if cleaned.startswith("380"):
        return "+" + cleaned

    # Otherwise, add Ukrainian country code '+38'
    return "+38" + cleaned


if __name__ == "__main__":
    # Test data
    raw_numbers: List[str] = [
        "067\t123 4567",
        "(095) 234-5678\n",
        "+380 44 123 4567",
        "380501234567",
        "    +38(050)123-32-34",
        "     0503451234",
        "(050)8889900",
        "38050-111-22-22",
        "38050 111 22 11   ",
    ]

    sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
    print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)