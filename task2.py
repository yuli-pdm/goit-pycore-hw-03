"""
Task 2.
Generate a sorted list of unique random numbers for a lottery ticket.
"""

import random
from typing import List


def get_numbers_ticket(min_num: int, max_num: int, quantity: int) -> List[int]:
    """
    Generate a list of unique random numbers within a given range.

    Args:
        min_num (int): Minimum possible number (>= 1).
        max_num (int): Maximum possible number (<= 1000).
        quantity (int): Amount of numbers to generate.

    Returns:
        List[int]: Sorted list of unique random numbers.
                   Returns empty list if parameters are invalid.
    """
    # Validate input parameters
    if min_num < 1 or max_num > 1000:
        return []

    if quantity <= 0:
        return []

    if quantity > (max_num - min_num + 1):
        return []

    # Generate unique random numbers
    numbers = set()

    while len(numbers) < quantity:
        numbers.add(random.randint(min_num, max_num))

    return sorted(numbers)


if __name__ == "__main__":
    # Test example
    lottery_numbers = get_numbers_ticket(1, 49, 6)
    print("Ваші лотерейні числа:", lottery_numbers)