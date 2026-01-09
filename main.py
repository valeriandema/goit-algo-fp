"""
Демонстрація функціональності однозв'язного списку
"""

from assignments.assignment1 import LinkedList


def main():
    demo_linked_list()


def demo_linked_list():
    """Демонстрація основних операцій зі списком"""

    # Базові операції
    print("=== Базові операції ===")
    ll = LinkedList()
    for i in [1, 2, 3]:
        ll.insert_at_end(i)
    ll.insert_at_beginning(0)
    print(f"Список: {ll.display()}")

    # Реверсування
    print("\n=== Реверсування ===")
    ll.reverse()
    print(f"Після реверсування: {ll.display()}")

    # Сортування
    print("\n=== Сортування ===")
    ll2 = LinkedList()
    for elem in [64, 34, 25, 12, 22, 11, 90, 5]:
        ll2.insert_at_end(elem)
    print(f"До сортування: {ll2.display()}")
    ll2.merge_sort()
    print(f"Після сортування: {ll2.display()}")

    # Злиття відсортованих списків
    print("\n=== Злиття відсортованих списків ===")
    list1 = LinkedList()
    for elem in [1, 3, 5, 7]:
        list1.insert_at_end(elem)
    list2 = LinkedList()
    for elem in [2, 4, 6, 8]:
        list2.insert_at_end(elem)
    merged = list1.merge_sorted_lists(list2)
    print(f"Об'єднаний список: {merged.display()}")


if __name__ == "__main__":
    main()
