"""
Task 1.
Calculate the number of days between a given date and today.
"""

from datetime import datetime
from typing import Optional


def get_days_from_today(date_string: str) -> Optional[int]:
    """
    Calculate the number of days between the given date and today.

    Args:
        date_string (str): Date in format 'YYYY-MM-DD'.

    Returns:
        Optional[int]: Number of days difference or None if input is invalid.
    """
    try:
        given_date = datetime.strptime(date_string, "%Y-%m-%d").date()
        today = datetime.today().date()
        delta = today - given_date
        return delta.days
    except ValueError:
        return None


if __name__ == "__main__":
    # Test examples
    print(get_days_from_today("2021-10-09"))
    print(get_days_from_today("invalid-date"))