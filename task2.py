import random

def get_numbers_ticket(min, max, quantity):
    # 1️⃣ Перевірка коректності параметрів
    if min < 1 or max > 1000:
        return []

    if quantity <= 0:
        return []

    if quantity > (max - min + 1):
        return []

    # 2️⃣ Генерація унікальних випадкових чисел
    numbers = set()

    while len(numbers) < quantity:
        numbers.add(random.randint(min, max))

    # 3️⃣ Повертаємо відсортований список
    return sorted(numbers)

lottery_numbers = get_numbers_ticket(1, 49, 6)
print("Ваші лотерейні числа:", lottery_numbers)