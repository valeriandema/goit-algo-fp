"""
Візуалізація обходу бінарного дерева (DFS та BFS)
"""

import uuid
from collections import deque
from typing import Dict, List, Tuple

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


class TreeTraversal:
    """Клас для обходу дерева та візуалізації"""

    def __init__(self, root: Node):
        """
        Ініціалізація з кореневим вузлом

        :param root: корінь дерева
        """
        self.root = root
        self.graph = nx.DiGraph()
        self.pos = {}
        self.node_colors = {}

    def generate_colors(self, n: int) -> List[str]:
        """
        Генерація кольорів від темного до світлого

        :param n: кількість кольорів
        :return: список кольорів у форматі HEX
        """
        colors = []
        for i in range(n):
            intensity = i / (n - 1) if n > 1 else 0

            r = int(10 + intensity * 100)
            g = int(30 + intensity * 160)
            b = int(110 + intensity * 100)

            color = f"#{r:02x}{g:02x}{b:02x}"
            colors.append(color)

        return colors

    def dfs_traversal(self) -> List[Tuple[str, str]]:
        """
        Обхід дерева в глибину (DFS) з використанням стека

        :return: список кортежів (id вузла, колір)
        """
        if not self.root:
            return []

        stack = [self.root]
        visited = []
        visited_set = set()

        while stack:
            node = stack.pop()

            if node.id not in visited_set:
                visited.append(node)
                visited_set.add(node.id)

                if node.right:
                    stack.append(node.right)
                if node.left:
                    stack.append(node.left)

        colors = self.generate_colors(len(visited))

        result = []
        for i, node in enumerate(visited):
            result.append((node.id, colors[i]))
            self.node_colors[node.id] = colors[i]

        return result

    def bfs_traversal(self) -> List[Tuple[str, str]]:
        """
        Обхід дерева в ширину (BFS) з використанням черги

        :return: список кортежів (id вузла, колір)
        """
        if not self.root:
            return []

        queue = deque([self.root])
        visited = []

        while queue:
            node = queue.popleft()
            visited.append(node)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        colors = self.generate_colors(len(visited))

        result = []
        for i, node in enumerate(visited):
            result.append((node.id, colors[i]))
            self.node_colors[node.id] = colors[i]

        return result

    def build_graph(self, node: Node, x=0, y=0, layer=1):
        """Побудова графа для візуалізації"""
        if node:
            self.graph.add_node(node.id, label=node.val)
            self.pos[node.id] = (x, y)

            if node.left:
                self.graph.add_edge(node.id, node.left.id)
                l = x - 1 / 2**layer
                self.build_graph(node.left, l, y - 1, layer + 1)

            if node.right:
                self.graph.add_edge(node.id, node.right.id)
                r = x + 1 / 2**layer
                self.build_graph(node.right, r, y - 1, layer + 1)

    def visualize_traversal(self, traversal_type="dfs", delay=0.5):
        """
        Візуалізація обходу дерева

        :param traversal_type: тип обходу ('dfs' або 'bfs')
        :param delay: затримка між кроками (секунди)
        """
        self.build_graph(self.root)

        if traversal_type == "dfs":
            traversal = self.dfs_traversal()
            title = "Обхід в глибину (DFS)"
        else:
            traversal = self.bfs_traversal()
            title = "Обхід в ширину (BFS)"

        labels = {node: data["label"] for node, data in self.graph.nodes(data=True)}

        plt.figure(figsize=(12, 8))
        plt.ion()

        node_colors = {node: "#cccccc" for node in self.graph.nodes()}

        for step, (node_id, color) in enumerate(traversal, 1):
            plt.clf()

            node_colors[node_id] = color

            colors_list = [node_colors[node] for node in self.graph.nodes()]
            nx.draw(
                self.graph,
                pos=self.pos,
                labels=labels,
                node_color=colors_list,
                node_size=2500,
                font_size=16,
                font_weight="bold",
                arrows=False,
                edge_color="gray",
            )

            node_value = labels[node_id]
            plt.title(
                f"{title}\nКрок {step}: Відвідуємо вузол {node_value}",
                fontsize=14,
                fontweight="bold",
            )

            visited_info = "Порядок обходу: "
            visited_nodes = []
            for i in range(step):
                node_val = labels[traversal[i][0]]
                visited_nodes.append(str(node_val))
            visited_info += " → ".join(visited_nodes)

            plt.text(
                0.5,
                -0.1,
                visited_info,
                horizontalalignment="center",
                transform=plt.gca().transAxes,
                fontsize=11,
                bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"),
            )

            plt.pause(delay)
            plt.draw()

        plt.title(f"{title} - Завершено", fontsize=14, fontweight="bold")
        plt.ioff()
        plt.show()

    def get_traversal_steps(self, traversal_type="dfs") -> List[Dict]:
        """
        Отримання кроків обходу для детального аналізу

        :param traversal_type: тип обходу ('dfs' або 'bfs')
        :return: список словників з інформацією про кожен крок
        """
        self.build_graph(self.root)

        if traversal_type == "dfs":
            traversal = self.dfs_traversal()
        else:
            traversal = self.bfs_traversal()

        labels = {node: data["label"] for node, data in self.graph.nodes(data=True)}

        steps = []
        for i, (node_id, color) in enumerate(traversal):
            steps.append(
                {
                    "step": i + 1,
                    "node_id": node_id,
                    "node_value": labels[node_id],
                    "color": color,
                }
            )

        return steps


def create_sample_tree() -> Node:
    """Створення прикладового дерева"""
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    root.right.right = Node(2)

    return root


def create_balanced_tree(height: int) -> Node:
    """Створення збалансованого дерева заданої висоти"""
    if height <= 0:
        return None

    value = 1
    queue = deque()
    root = Node(value)
    queue.append((root, 0))
    value += 1

    while queue:
        node, level = queue.popleft()
        if level < height - 1:
            node.left = Node(value)
            queue.append((node.left, level + 1))
            value += 1

            node.right = Node(value)
            queue.append((node.right, level + 1))
            value += 1

    return root


def demo():
    tree = create_sample_tree()
    traversal = TreeTraversal(tree)

    print("\n1. Обхід в глибину (DFS)")
    print("-" * 40)
    dfs_steps = traversal.get_traversal_steps("dfs")
    print("Порядок обходу:")
    for step in dfs_steps:
        print(
            f"  Крок {step['step']}: Вузол {step['node_value']} "
            f"(колір: {step['color']})"
        )

    print("\nВізуалізація DFS...")
    print("(Кожен крок відображається з затримкою)")
    traversal.visualize_traversal("dfs", delay=1)

    print("\n2. Обхід в ширину (BFS)")
    print("-" * 40)
    bfs_steps = traversal.get_traversal_steps("bfs")
    print("Порядок обходу:")
    for step in bfs_steps:
        print(
            f"  Крок {step['step']}: Вузол {step['node_value']} "
            f"(колір: {step['color']})"
        )

    print("\nВізуалізація BFS...")
    print("(Кожен крок відображається з затримкою)")
    traversal.visualize_traversal("bfs", delay=1)


if __name__ == "__main__":
    demo()
