"""
Завдання 7: Метод Монте-Карло для симуляції кидання двох кубиків
"""

import random
from collections import Counter
from typing import Dict

import matplotlib.pyplot as plt
import numpy as np


class MonteCarloSimulation:
    """Клас для симуляції методом Монте-Карло"""

    def __init__(self, num_trials: int = 100000):
        """
        Ініціалізація симуляції

        :param num_trials: кількість кидків для симуляції
        """
        self.num_trials = num_trials
        self.results = None
        self.probabilities = None

        # Аналітичні ймовірності (теоретичні)
        self.analytical_probabilities = {
            2: 1 / 36,  # (1,1)
            3: 2 / 36,  # (1,2), (2,1)
            4: 3 / 36,  # (1,3), (2,2), (3,1)
            5: 4 / 36,  # (1,4), (2,3), (3,2), (4,1)
            6: 5 / 36,  # (1,5), (2,4), (3,3), (4,2), (5,1)
            7: 6 / 36,  # (1,6), (2,5), (3,4), (4,3), (5,2), (6,1)
            8: 5 / 36,  # (2,6), (3,5), (4,4), (5,3), (6,2)
            9: 4 / 36,  # (3,6), (4,5), (5,4), (6,3)
            10: 3 / 36,  # (4,6), (5,5), (6,4)
            11: 2 / 36,  # (5,6), (6,5)
            12: 1 / 36,  # (6,6)
        }

    def simulate(self) -> Dict[int, int]:
        """
        Симуляція кидків двох кубиків

        :return: словник з кількістю появ кожної суми
        """
        results = []

        for _ in range(self.num_trials):
            die1 = random.randint(1, 6)
            die2 = random.randint(1, 6)
            total = die1 + die2
            results.append(total)

        self.results = Counter(results)
        return self.results

    def calculate_probabilities(self) -> Dict[int, float]:
        """
        Обчислення ймовірностей на основі симуляції

        :return: словник з ймовірностями для кожної суми
        """
        if self.results is None:
            self.simulate()

        self.probabilities = {}
        for sum_value in range(2, 13):
            count = self.results.get(sum_value, 0)
            self.probabilities[sum_value] = count / self.num_trials

        return self.probabilities

    def compare_with_analytical(self) -> Dict[int, Dict]:
        """
        Порівняння результатів симуляції з аналітичними

        :return: словник з порівнянням результатів
        """
        if self.probabilities is None:
            self.calculate_probabilities()

        comparison = {}
        for sum_value in range(2, 13):
            monte_carlo_prob = self.probabilities[sum_value]
            analytical_prob = self.analytical_probabilities[sum_value]

            comparison[sum_value] = {
                "monte_carlo": monte_carlo_prob,
                "analytical": analytical_prob,
                "difference": abs(monte_carlo_prob - analytical_prob),
                "relative_error": abs(monte_carlo_prob - analytical_prob)
                / analytical_prob
                * 100,
            }

        return comparison

    def print_table(self, comparison: Dict = None):
        """
        Виведення таблиці результатів

        :param comparison: результати порівняння
        """
        if comparison is None:
            comparison = self.compare_with_analytical()

        print("\n" + "=" * 85)
        print("ТАБЛИЦЯ ЙМОВІРНОСТЕЙ ДЛЯ СУМИ ДВОХ КУБИКІВ")
        print("=" * 85)
        print(f"Кількість кидків: {self.num_trials:,}")
        print("-" * 85)

        # Заголовок таблиці
        print(
            f"{'Сума':<6} {'Монте-Карло':<15} {'Аналітична':<15} {'Різниця':<12} {'Відносна помилка':<15}"
        )
        print("-" * 85)

        # Дані таблиці
        for sum_value in range(2, 13):
            data = comparison[sum_value]
            mc_prob = data["monte_carlo"] * 100
            an_prob = data["analytical"] * 100
            diff = data["difference"] * 100
            rel_err = data["relative_error"]

            # Визначаємо кількість комбінацій для аналітичної ймовірності
            combinations = int(data["analytical"] * 36)

            print(
                f"{sum_value:<6} {mc_prob:>6.2f}% ({self.results[sum_value]:>6}) "
                f"{an_prob:>6.2f}% ({combinations}/36) "
                f"{diff:>8.4f}% "
                f"{rel_err:>10.2f}%"
            )

        print("-" * 85)

        # Статистика
        avg_error = np.mean([data["relative_error"] for data in comparison.values()])
        max_error = max([data["relative_error"] for data in comparison.values()])

        print(f"\nСередня відносна помилка: {avg_error:.3f}%")
        print(f"Максимальна відносна помилка: {max_error:.3f}%")

        if avg_error < 1:
            print("✅ Відмінна точність симуляції!")
        elif avg_error < 2:
            print("✅ Хороша точність симуляції")
        else:
            print("⚠️ Прийнятна точність симуляції")

    def plot_comparison(self):
        """Візуалізація порівняння результатів"""
        if self.probabilities is None:
            self.calculate_probabilities()

        # Підготовка даних
        sums = list(range(2, 13))
        monte_carlo_probs = [self.probabilities[s] * 100 for s in sums]
        analytical_probs = [self.analytical_probabilities[s] * 100 for s in sums]

        # Створення графіка
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))

        # Верхній графік - порівняння ймовірностей
        x = np.arange(len(sums))
        width = 0.35

        bars1 = ax1.bar(
            x - width / 2,
            monte_carlo_probs,
            width,
            label="Монте-Карло",
            color="steelblue",
            alpha=0.8,
        )
        bars2 = ax1.bar(
            x + width / 2,
            analytical_probs,
            width,
            label="Аналітичні",
            color="coral",
            alpha=0.8,
        )

        ax1.set_xlabel("Сума двох кубиків", fontsize=12)
        ax1.set_ylabel("Ймовірність (%)", fontsize=12)
        ax1.set_title(
            f"Порівняння ймовірностей (n = {self.num_trials:,} кидків)",
            fontsize=14,
            fontweight="bold",
        )
        ax1.set_xticks(x)
        ax1.set_xticklabels(sums)
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # Додавання значень на стовпчики
        for bar in bars1:
            height = bar.get_height()
            ax1.text(
                bar.get_x() + bar.get_width() / 2.0,
                height,
                f"{height:.1f}%",
                ha="center",
                va="bottom",
                fontsize=9,
            )

        for bar in bars2:
            height = bar.get_height()
            ax1.text(
                bar.get_x() + bar.get_width() / 2.0,
                height,
                f"{height:.1f}%",
                ha="center",
                va="bottom",
                fontsize=9,
            )

        # Нижній графік - лінійний графік з обома результатами
        ax2.plot(
            sums,
            monte_carlo_probs,
            "o-",
            label="Монте-Карло",
            linewidth=2,
            markersize=8,
            color="steelblue",
        )
        ax2.plot(
            sums,
            analytical_probs,
            "s--",
            label="Аналітичні",
            linewidth=2,
            markersize=6,
            color="coral",
            alpha=0.7,
        )

        ax2.set_xlabel("Сума двох кубиків", fontsize=12)
        ax2.set_ylabel("Ймовірність (%)", fontsize=12)
        ax2.set_title("Розподіл ймовірностей", fontsize=14, fontweight="bold")
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        ax2.set_xticks(sums)

        # Заповнення області під кривими
        ax2.fill_between(sums, monte_carlo_probs, alpha=0.2, color="steelblue")
        ax2.fill_between(sums, analytical_probs, alpha=0.2, color="coral")

        plt.tight_layout()
        plt.show()


def run_simulation(num_trials: int = 100000, show_plots: bool = True):
    """
    Запуск повної симуляції з візуалізацією

    :param num_trials: кількість кидків
    :param show_plots: чи показувати графіки
    """
    print("\n" + "#" * 85)
    print("СИМУЛЯЦІЯ МЕТОДОМ МОНТЕ-КАРЛО: КИДАННЯ ДВОХ КУБИКІВ")
    print("#" * 85)

    # Створення та запуск симуляції
    simulation = MonteCarloSimulation(num_trials)

    print(f"\n⏳ Виконується симуляція {num_trials:,} кидків...")
    simulation.simulate()
    print("✅ Симуляція завершена!")

    # Розрахунок ймовірностей
    simulation.calculate_probabilities()

    # Порівняння з аналітичними результатами
    comparison = simulation.compare_with_analytical()

    # Виведення таблиці
    simulation.print_table(comparison)

    # Візуалізація
    if show_plots:
        print("\n📊 Побудова графіків...")
        simulation.plot_comparison()


def demo():
    """Демонстрація методу Монте-Карло"""
    run_simulation(100000, show_plots=True)
    print("\n" + "=" * 85)


if __name__ == "__main__":
    demo()
