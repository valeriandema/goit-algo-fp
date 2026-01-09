"""
Завдання 6: Жадібні алгоритми та динамічне програмування
Вибір їжі з найбільшою сумарною калорійністю в межах обмеженого бюджету
"""

from typing import Dict, List, Tuple

ITEMS = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: Dict, budget: int) -> Tuple[List[str], int, int]:
    """
    Жадібний алгоритм для вибору страв з максимальним співвідношенням калорій до вартості

    :param items: словник з стравами та їх параметрами
    :param budget: доступний бюджет
    :return: кортеж (список обраних страв, загальна калорійність, загальна вартість)
    """
    if budget <= 0:
        return [], 0, 0

    # Обчислюємо співвідношення калорій до вартості для кожної страви
    efficiency = []
    for name, params in items.items():
        if params["cost"] > 0:  # Уникаємо ділення на нуль
            ratio = params["calories"] / params["cost"]
            efficiency.append((name, ratio, params["cost"], params["calories"]))

    # Сортуємо за співвідношенням (від більшого до меншого)
    efficiency.sort(key=lambda x: x[1], reverse=True)

    selected_items = []
    total_cost = 0
    total_calories = 0

    # Жадібно вибираємо страви
    for name, ratio, cost, calories in efficiency:
        if total_cost + cost <= budget:
            selected_items.append(name)
            total_cost += cost
            total_calories += calories

    return selected_items, total_calories, total_cost


def dynamic_programming(items: Dict, budget: int) -> Tuple[List[str], int, int]:
    """
    Алгоритм динамічного програмування для оптимального вибору страв
    (Задача про рюкзак 0/1)

    :param items: словник з стравами та їх параметрами
    :param budget: доступний бюджет
    :return: кортеж (список обраних страв, загальна калорійність, загальна вартість)
    """
    if budget <= 0:
        return [], 0, 0

    # Перетворюємо словник у списки для зручності
    item_names = list(items.keys())
    n = len(item_names)

    if n == 0:
        return [], 0, 0

    # Створюємо таблицю DP
    # dp[i][w] = максимальна калорійність при використанні перших i предметів з бюджетом w
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Заповнюємо таблицю DP
    for i in range(1, n + 1):
        item_name = item_names[i - 1]
        cost = items[item_name]["cost"]
        calories = items[item_name]["calories"]

        for w in range(budget + 1):
            # Не беремо поточний предмет
            dp[i][w] = dp[i - 1][w]

            # Беремо поточний предмет, якщо вистачає бюджету
            if cost <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - cost] + calories)

    # Відновлюємо оптимальний набір страв
    selected_items = []
    total_calories = dp[n][budget]
    total_cost = 0
    w = budget

    for i in range(n, 0, -1):
        # Якщо значення змінилося, значить цей предмет був взятий
        if dp[i][w] != dp[i - 1][w]:
            item_name = item_names[i - 1]
            selected_items.append(item_name)
            total_cost += items[item_name]["cost"]
            w -= items[item_name]["cost"]

    # Повертаємо у правильному порядку
    selected_items.reverse()

    return selected_items, total_calories, total_cost


def demo():
    """Демонстрація роботи алгоритмів"""
    print("\n" + "#" * 70)
    print("ДЕМОНСТРАЦІЯ: Жадібні алгоритми та динамічне програмування")
    print("#" * 70)

    # Показуємо доступні страви
    print("\nДОСТУПНІ СТРАВИ:")
    print("-" * 40)
    for name, params in ITEMS.items():
        print(
            f"  {name:<12} - Вартість: {params['cost']:>3} грн, Калорії: {params['calories']:>3}"
        )

    # Детальний приклад
    print("\n" + "#" * 70)
    print("ДЕТАЛЬНИЙ ПРИКЛАД (Бюджет: 100 грн)")
    print("#" * 70)

    budget = 100

    # Жадібний алгоритм
    print("\n1. ЖАДІБНИЙ АЛГОРИТМ:")
    print("-" * 40)
    greedy_items, greedy_calories, greedy_cost = greedy_algorithm(ITEMS, budget)
    print(f"   Обрані страви: {', '.join(greedy_items)}")
    print(f"   Загальна калорійність: {greedy_calories}")
    print(f"   Загальна вартість: {greedy_cost} грн")
    print(f"   Залишок бюджету: {budget - greedy_cost} грн")

    # Динамічне програмування
    print("\n2. ДИНАМІЧНЕ ПРОГРАМУВАННЯ:")
    print("-" * 40)
    dp_items, dp_calories, dp_cost = dynamic_programming(ITEMS, budget)
    print(f"   Обрані страви: {', '.join(dp_items)}")
    print(f"   Загальна калорійність: {dp_calories}")
    print(f"   Загальна вартість: {dp_cost} грн")
    print(f"   Залишок бюджету: {budget - dp_cost} грн")


if __name__ == "__main__":
    demo()
