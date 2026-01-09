"""
Візуалізація бінарної купи (піраміди)
"""

import heapq
import uuid
from typing import List, Optional

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    """Клас для представлення вузла бінарного дерева"""

    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


class BinaryHeap:
    """Клас для роботи з бінарною купою та її візуалізації"""

    def __init__(self, heap_type="min"):
        """
        Ініціалізація бінарної купи

        :param heap_type: 'min' для мін-купи, 'max' для макс-купи
        """
        self.heap_type = heap_type
        self.heap = []

    def insert(self, value):
        """Вставка елемента в купу"""
        if self.heap_type == "min":
            heapq.heappush(self.heap, value)
        else:
            heapq.heappush(self.heap, -value)

    def build_heap(self, array: List[int]):
        """Побудова купи з масиву"""
        if self.heap_type == "min":
            self.heap = array.copy()
            heapq.heapify(self.heap)
        else:
            self.heap = [-x for x in array]
            heapq.heapify(self.heap)

    def get_array(self):
        """Отримання масиву купи"""
        if self.heap_type == "min":
            return self.heap.copy()
        else:
            return [-x for x in self.heap]

    def build_tree_from_heap(self) -> Optional[Node]:
        """
        Побудова бінарного дерева з масиву купи

        :return: корінь дерева
        """
        if not self.heap:
            return None

        values = self.get_array()

        nodes = []
        for i, val in enumerate(values):
            level = self._get_level(i)
            color = self._get_color_by_level(level)
            nodes.append(Node(val, color))

        for i in range(len(nodes)):
            left_index = 2 * i + 1
            right_index = 2 * i + 2

            if left_index < len(nodes):
                nodes[i].left = nodes[left_index]
            if right_index < len(nodes):
                nodes[i].right = nodes[right_index]

        return nodes[0] if nodes else None

    def _get_level(self, index):
        """Визначення рівня вузла за його індексом"""
        import math

        if index == 0:
            return 0
        return int(math.log2(index + 1))

    def _get_color_by_level(self, level):
        """Визначення кольору вузла залежно від рівня"""
        colors = [
            "#ff6b6b",
            "#4ecdc4",
            "#45b7d1",
            "#96ceb4",
            "#feca57",
            "#dfe4ea",
        ]
        return colors[level % len(colors)]


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    """Додавання ребер до графа для візуалізації"""
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2**layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2**layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_heap(heap: BinaryHeap, title="Бінарна купа"):
    """
    Візуалізація бінарної купи у вигляді дерева

    :param heap: об'єкт бінарної купи
    :param title: заголовок графіка
    """
    tree_root = heap.build_tree_from_heap()

    if not tree_root:
        print("Купа порожня")
        return

    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.figure(figsize=(12, 8))
    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors,
        font_size=16,
        font_weight="bold",
        edge_color="gray",
        linewidths=2,
        node_shape="o",
    )

    plt.title(title, fontsize=18, fontweight="bold")

    heap_array = heap.get_array()
    plt.text(
        0.5,
        -0.1,
        f"Масив купи: {heap_array}",
        horizontalalignment="center",
        transform=plt.gca().transAxes,
        fontsize=12,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="lightgray"),
    )

    plt.axis("off")
    plt.tight_layout()
    plt.show()


def create_min_heap(array: List[int]) -> BinaryHeap:
    """Створення мін-купи з масиву"""
    heap = BinaryHeap(heap_type="min")
    heap.build_heap(array)
    return heap


def create_max_heap(array: List[int]) -> BinaryHeap:
    """Створення макс-купи з масиву"""
    heap = BinaryHeap(heap_type="max")
    heap.build_heap(array)
    return heap


def demo():
    """Демонстрація візуалізації бінарної купи"""
    print("=== Візуалізація бінарної купи ===\n")

    print("1. Створення та візуалізація МІН-купи")
    print("-" * 40)

    array1 = [4, 10, 3, 5, 1, 8, 9, 7, 2, 6]
    print(f"Початковий масив: {array1}")

    min_heap = create_min_heap(array1)
    print(f"Масив після heapify (мін-купа): {min_heap.get_array()}")
    print("Візуалізація мін-купи...")
    draw_heap(min_heap, "Мін-купа (Min Heap)")

    print("\n2. Створення та візуалізація МАКС-купи")
    print("-" * 40)

    array2 = [4, 10, 3, 5, 1, 8, 9, 7, 2, 6]
    print(f"Початковий масив: {array2}")

    max_heap = create_max_heap(array2)
    print(f"Масив після heapify (макс-купа): {max_heap.get_array()}")
    print("Візуалізація макс-купи...")
    draw_heap(max_heap, "Макс-купа (Max Heap)")

    print("\n3. Поступова побудова купи")
    print("-" * 40)

    heap3 = BinaryHeap(heap_type="min")
    elements = [15, 10, 20, 8, 25, 12, 18]

    print("Додаємо елементи по одному:")
    for elem in elements:
        heap3.insert(elem)
        print(f"Додано {elem}: {heap3.get_array()}")

    print("\nВізуалізація результату...")
    draw_heap(heap3, "Купа після поступового додавання")

    print("\n4. Приклад з завдання")
    print("-" * 40)

    array4 = [0, 4, 1, 5, 10, 3]
    print(f"Масив як на картинці: {array4}")

    heap4 = BinaryHeap(heap_type="min")
    heap4.heap = array4
    print("Візуалізація дерева з прикладу...")
    draw_heap(heap4, "Дерево з прикладу завдання")

    print("\n=== Кінець демонстрації ===")


if __name__ == "__main__":
    demo()
