"""
Реалізація фрактала "дерево Піфагора" за допомогою рекурсії
"""

import math

import matplotlib.pyplot as plt


class PythagorTree:
    """Клас для створення фрактала 'дерево Піфагора'"""

    def __init__(self, initial_size=100, angle=45, reduction_factor=0.75):
        """
        Ініціалізація параметрів дерева

        :param initial_size: початковий розмір стовбура
        :param angle: кут між гілками (в градусах)
        :param reduction_factor: коефіцієнт зменшення довжини гілок
        """
        self.initial_size = initial_size
        self.angle = angle
        self.reduction_factor = reduction_factor
        self.branches = []

    def _draw_branch(self, x_start, y_start, length, angle_deg, level, max_level):
        """
        Рекурсивне малювання гілки дерева

        :param x_start: початкова x-координата
        :param y_start: початкова y-координата
        :param length: довжина гілки
        :param angle_deg: кут нахилу гілки (в градусах)
        :param level: поточний рівень рекурсії
        :param max_level: максимальний рівень рекурсії
        """
        if level > max_level:
            return

        angle_rad = math.radians(angle_deg)
        x_end = x_start + length * math.sin(angle_rad)
        y_end = y_start + length * math.cos(angle_rad)

        color_intensity = 1 - (level / max_level) * 0.7
        line_width = max(1, 5 * (1 - level / max_level))

        self.branches.append(
            {
                "start": (x_start, y_start),
                "end": (x_end, y_end),
                "level": level,
                "color": (color_intensity * 0.5, color_intensity * 0.3, 0),
                "width": line_width,
            }
        )

        new_length = length * self.reduction_factor

        self._draw_branch(
            x_end,
            y_end,
            new_length,
            angle_deg - self.angle,
            level + 1,
            max_level,
        )

        self._draw_branch(
            x_end,
            y_end,
            new_length,
            angle_deg + self.angle,
            level + 1,
            max_level,
        )

    def draw(self, level):
        """
        Малювання дерева Піфагора

        :param level: рівень рекурсії
        """
        self.branches = []

        fig, ax = plt.subplots(1, 1, figsize=(12, 10))

        self._draw_branch(0, 0, self.initial_size, 0, 1, level)

        for branch in self.branches:
            x_coords = [branch["start"][0], branch["end"][0]]
            y_coords = [branch["start"][1], branch["end"][1]]

            depth_ratio = branch["level"] / level

            if depth_ratio < 0.5:
                color = plt.cm.copper(0.3 + depth_ratio * 0.4)
            else:
                color = plt.cm.YlGn(0.3 + (depth_ratio - 0.5) * 1.4)

            ax.plot(
                x_coords,
                y_coords,
                color=color,
                linewidth=branch["width"],
                solid_capstyle="round",
            )

        all_points = [(b["start"], b["end"]) for b in self.branches]
        if all_points:
            xs = [p[0] for points in all_points for p in points]
            ys = [p[1] for points in all_points for p in points]

            margin = self.initial_size * 0.3
            ax.set_xlim(min(xs) - margin, max(xs) + margin)
            ax.set_ylim(min(ys) - margin, max(ys) + margin)

        ax.set_aspect("equal")
        ax.set_facecolor("#fafafa")

        ground_y = -self.initial_size * 0.1
        ax.axhspan(
            ymin=ax.get_ylim()[0],
            ymax=ground_y,
            facecolor="#8B7355",
            alpha=0.3,
        )
        title = f"Дерево Піфагора (рівень: {level}, кут: {self.angle}°)"
        ax.set_title(
            title,
            fontsize=14,
            fontweight="bold",
        )
        ax.grid(True, alpha=0.2, linestyle="--")
        ax.set_xlabel("X", fontsize=12)
        ax.set_ylabel("Y", fontsize=12)

        info_text = f"Початкова довжина: {self.initial_size}\n"
        info_text += f"Кут розгалуження: {self.angle}°\n"
        info_text += f"Коефіцієнт зменшення: {self.reduction_factor}\n"
        info_text += f"Кількість гілок: {len(self.branches)}"
        ax.text(
            0.02,
            0.98,
            info_text,
            transform=ax.transAxes,
            verticalalignment="top",
            bbox=dict(boxstyle="round", facecolor="wheat", alpha=0.9),
            fontsize=11,
        )

        plt.tight_layout()
        plt.show()

        return fig


def demo():
    print("=== Фрактальне дерево Піфагора ===")

    while True:
        try:
            level = input("Введіть рівень рекурсії (1-12, рекомендовано 7-10): ")
            level = int(level)
            if 1 <= level <= 12:
                break
            else:
                print("Рівень має бути від 1 до 12")
        except ValueError:
            print("Введіть ціле число")
        except KeyboardInterrupt:
            print("\nВихід...")
            return

    print("\nКут розгалуження (типово 25°):")
    print("  15° - вузькі розгалуження")
    print("  25° - класичне дерево")
    print("  35° - широкі розгалуження")
    print("  45° - дуже широке дерево")

    angle_input = input("Введіть кут (або Enter для 25°): ").strip()
    if angle_input:
        try:
            angle = float(angle_input)
            if not 10 <= angle <= 60:
                print("Використовуємо стандартний кут 25°")
                angle = 25
        except ValueError:
            print("Використовуємо стандартний кут 25°")
            angle = 25
    else:
        angle = 25

    reduction_input = input(
        "Коефіцієнт зменшення гілок (0.5-0.9, Enter для 0.75): "
    ).strip()
    if reduction_input:
        try:
            reduction = float(reduction_input)
            if not 0.5 <= reduction <= 0.9:
                print("Використовуємо стандартний коефіцієнт 0.75")
                reduction = 0.75
        except ValueError:
            print("Використовуємо стандартний коефіцієнт 0.75")
            reduction = 0.75
    else:
        reduction = 0.75

    print(
        f"\nМалюємо дерево з рівнем {level}, кутом {angle}° "
        f"та коефіцієнтом {reduction}..."
    )

    tree = PythagorTree(initial_size=100, angle=angle, reduction_factor=reduction)
    tree.draw(level)


if __name__ == "__main__":
    demo()
