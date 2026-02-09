"""
Task 4.
Return a list of users whose birthdays are within the next 7 days (including today).
If a birthday falls on a weekend, the congratulation date is moved to the next Monday.
"""

from datetime import datetime, date, timedelta
from typing import Dict, List


def get_upcoming_birthdays(users: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """
    Get upcoming birthdays for the next 7 days (including today).

    Args:
        users (List[Dict[str, str]]): List of dicts with keys:
            - "name": user's name
            - "birthday": date string in format "YYYY.MM.DD"

    Returns:
        List[Dict[str, str]]: List of dicts with keys:
            - "name": user's name
            - "congratulation_date": date string in format "YYYY.MM.DD"
    """
    today: date = datetime.today().date()
    end_date: date = today + timedelta(days=7)

    result: List[Dict[str, str]] = []

    for user in users:
        birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        birthday_this_year = birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        if today <= birthday_this_year <= end_date:
            congratulation_date = birthday_this_year

            # weekday(): Mon=0 ... Sat=5, Sun=6
            if congratulation_date.weekday() == 5:        # Saturday
                congratulation_date += timedelta(days=2)  # -> Monday
            elif congratulation_date.weekday() == 6:      # Sunday
                congratulation_date += timedelta(days=1)  # -> Monday

            result.append(
                {
                    "name": user["name"],
                    "congratulation_date": congratulation_date.strftime("%Y.%m.%d"),
                }
            )

    return result


if __name__ == "__main__":
    # Test example
    users = [
        {"name": "John Doe", "birthday": "1985.01.23"},
        {"name": "Jane Smith", "birthday": "1990.01.27"},
    ]

    print(get_upcoming_birthdays(users))