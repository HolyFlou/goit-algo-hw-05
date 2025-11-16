from typing import Callable
from re import findall

def generator_numbers(text: str):
    numbers = findall(r" \d+\.\d+ ", text) # Шукаємо числа в string і записуємо їх як список
    for num in numbers:
        yield num # Повертаємо кожне число
def sum_profit(text: str, func: Callable):
    profit = 0
    gen = func(text) # Запускаємо генератор чисел
    while True: # Цей цикл для того щоб програма працювала поки числа не закінчаться
        try:
            profit += float(next(gen))
        except StopIteration:
            return profit
text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")