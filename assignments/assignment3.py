import heapq
from typing import Dict, List, Tuple

import matplotlib.pyplot as plt
import networkx as nx

"""
Реалізація алгоритму Дейкстри для знаходження найкоротших шляхів у зваженому
графі з використанням бінарної купи
"""


class Graph:
    """Клас для представлення зваженого графа"""

    def __init__(self, directed=False):
        """
        Ініціалізація графа

        :param directed: чи є граф орієнтованим
        """
        self.vertices = {}
        self.directed = directed

    def add_vertex(self, vertex):
        """Додавання вершини до графа"""
        if vertex not in self.vertices:
            self.vertices[vertex] = {}

    def add_edge(self, from_vertex, to_vertex, weight):
        """
        Додавання ребра до графа

        :param from_vertex: початкова вершина
        :param to_vertex: кінцева вершина
        :param weight: вага ребра
        """
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)

        self.vertices[from_vertex][to_vertex] = weight

        if not self.directed:
            self.vertices[to_vertex][from_vertex] = weight

    def get_neighbors(self, vertex):
        """Отримання сусідів вершини"""
        return self.vertices.get(vertex, {})

    def get_vertices(self):
        """Отримання всіх вершин графа"""
        return list(self.vertices.keys())

    def get_edges(self):
        """Отримання всіх ребер графа"""
        edges = []
        for vertex in self.vertices:
            for neighbor, weight in self.vertices[vertex].items():
                if self.directed or vertex < neighbor:
                    edges.append((vertex, neighbor, weight))
        return edges


class DijkstraAlgorithm:
    """Реалізація алгоритму Дейкстри з використанням бінарної купи"""

    def __init__(self, graph: Graph):
        """
        Ініціалізація алгоритму

        :param graph: граф для обробки
        """
        self.graph = graph

    def find_shortest_paths(self, start_vertex) -> Tuple[Dict, Dict]:
        """
        Знаходження найкоротших шляхів від початкової вершини до всіх інших
        використовуючи алгоритм Дейкстри з бінарною купою

        :param start_vertex: початкова вершина
        :return: кортеж (відстані, попередники)
        """
        distances = {vertex: float("inf") for vertex in self.graph.get_vertices()}
        distances[start_vertex] = 0

        predecessors = {vertex: None for vertex in self.graph.get_vertices()}

        visited = set()

        heap = [(0, start_vertex)]

        while heap:
            current_distance, current_vertex = heapq.heappop(heap)

            if current_vertex in visited:
                continue

            visited.add(current_vertex)

            if current_distance > distances[current_vertex]:
                continue

            for neighbor, weight in self.graph.get_neighbors(current_vertex).items():
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    predecessors[neighbor] = current_vertex
                    heapq.heappush(heap, (distance, neighbor))

        return distances, predecessors

    def reconstruct_path(self, predecessors: Dict, start_vertex, end_vertex) -> List:
        """
        Відновлення шляху від початкової до кінцевої вершини

        :param predecessors: словник попередників
        :param start_vertex: початкова вершина
        :param end_vertex: кінцева вершина
        :return: список вершин, що утворюють шлях
        """
        path = []
        current = end_vertex

        if predecessors[current] is None and current != start_vertex:
            return []

        while current is not None:
            path.append(current)
            current = predecessors[current]

        return path[::-1]

    def find_shortest_path(self, start_vertex, end_vertex) -> Tuple[List, float]:
        """
        Знаходження найкоротшого шляху між двома вершинами

        :param start_vertex: початкова вершина
        :param end_vertex: кінцева вершина
        :return: кортеж (шлях, відстань)
        """
        distances, predecessors = self.find_shortest_paths(start_vertex)
        path = self.reconstruct_path(predecessors, start_vertex, end_vertex)
        distance = distances[end_vertex]

        return path, distance


class GraphVisualizer:
    """Клас для візуалізації графа та результатів алгоритму Дейкстри"""

    @staticmethod
    def visualize_graph(
        graph: Graph,
        shortest_paths: Dict = None,
        start_vertex=None,
        highlighted_path: List = None,
    ):
        """
        Візуалізація графа з можливістю виділення найкоротших шляхів

        :param graph: граф для візуалізації
        :param shortest_paths: словник найкоротших відстаней
        :param start_vertex: початкова вершина
        :param highlighted_path: шлях для виділення
        """
        G = nx.DiGraph() if graph.directed else nx.Graph()

        for vertex in graph.get_vertices():
            G.add_node(vertex)

        for from_v, to_v, weight in graph.get_edges():
            G.add_edge(from_v, to_v, weight=weight)

        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(G, k=2, iterations=50)

        node_colors = []
        for node in G.nodes():
            if node == start_vertex:
                node_colors.append("lightgreen")
            elif highlighted_path and node in highlighted_path:
                node_colors.append("lightcoral")
            else:
                node_colors.append("lightblue")

        nx.draw_networkx_nodes(
            G, pos, node_color=node_colors, node_size=1000, alpha=0.9
        )

        labels = {}
        for node in G.nodes():
            if shortest_paths and start_vertex and node in shortest_paths:
                dist = shortest_paths[node]
                if dist == float("inf"):
                    labels[node] = f"{node}\n(∞)"
                else:
                    labels[node] = f"{node}\n({dist:.1f})"
            else:
                labels[node] = str(node)

        nx.draw_networkx_labels(G, pos, labels, font_size=10, font_weight="bold")

        edge_colors = []
        edge_widths = []

        for edge in G.edges():
            if highlighted_path:
                path_edges = [
                    (highlighted_path[i], highlighted_path[i + 1])
                    for i in range(len(highlighted_path) - 1)
                ]
                if edge in path_edges or (edge[1], edge[0]) in path_edges:
                    edge_colors.append("red")
                    edge_widths.append(3)
                else:
                    edge_colors.append("gray")
                    edge_widths.append(1)
            else:
                edge_colors.append("gray")
                edge_widths.append(1)

        nx.draw_networkx_edges(
            G,
            pos,
            edge_color=edge_colors,
            width=edge_widths,
            alpha=0.6,
            arrows=graph.directed,
            arrowsize=20,
            arrowstyle="->",
        )

        edge_labels = nx.get_edge_attributes(G, "weight")
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=9)

        title = "Зважений граф"
        if start_vertex:
            title += f" - Найкоротші шляхи від вершини {start_vertex}"
        if highlighted_path:
            title += f"\nВиділений шлях: {' → '.join(map(str, highlighted_path))}"

        plt.title(title, fontsize=14, fontweight="bold")
        plt.axis("off")
        plt.tight_layout()
        plt.show()


def create_sample_graph():
    """Створення прикладового графа для демонстрації"""
    graph = Graph(directed=False)

    edges = [
        ("A", "B", 4),
        ("A", "C", 2),
        ("B", "C", 1),
        ("B", "D", 5),
        ("C", "D", 8),
        ("C", "E", 10),
        ("D", "E", 2),
        ("D", "F", 6),
        ("E", "F", 3),
        ("B", "G", 3),
        ("G", "F", 1),
    ]

    for from_v, to_v, weight in edges:
        graph.add_edge(from_v, to_v, weight)

    return graph


def demo():
    """Демонстрація роботи алгоритму Дейкстри"""
    print("=== Алгоритм Дейкстри ===")
    print("Знаходження найкоротших шляхів у зваженому графі")
    print("з використанням бінарної купи\n")

    graph = create_sample_graph()

    print("Граф створено з вершинами:", sorted(graph.get_vertices()))
    print("\nРебра графа:")
    for from_v, to_v, weight in sorted(graph.get_edges()):
        print(f"  {from_v} -- {to_v}: вага {weight}")

    dijkstra = DijkstraAlgorithm(graph)

    start_vertex = "A"
    print(f"\nПочаткова вершина: {start_vertex}")

    distances, predecessors = dijkstra.find_shortest_paths(start_vertex)

    print(f"\nНайкоротші відстані від вершини {start_vertex}:")
    for vertex in sorted(distances.keys()):
        if distances[vertex] == float("inf"):
            print(f"  до {vertex}: недосяжна")
        else:
            print(f"  до {vertex}: {distances[vertex]}")

    print("\nВізуалізація графа з найкоротшими відстанями...")
    visualizer = GraphVisualizer()
    visualizer.visualize_graph(graph, distances, start_vertex)

    end_vertex = "F"
    path, distance = dijkstra.find_shortest_path(start_vertex, end_vertex)

    print(f"\nНайкоротший шлях від {start_vertex} до {end_vertex}:")
    print(f"  Шлях: {' → '.join(path)}")
    print(f"  Відстань: {distance}")

    print("\nВізуалізація з виділеним шляхом...")
    visualizer.visualize_graph(graph, distances, start_vertex, path)

    print("\n=== Завершення демонстрації ===")


if __name__ == "__main__":
    demo()
