"""
Реалізація однозв'язного списку з функціями реверсування, сортування та злиття
"""


class Node:
    """Вузол однозв'язного списку"""

    def __init__(self, data=None):
        self.data = data
        self.next = None


class LinkedList:
    """Клас однозв'язного списку"""

    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        """Вставка елемента на початок списку"""
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        """Вставка елемента в кінець списку"""
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = new_node

    def display(self):
        """Виведення елементів списку"""
        elements = []
        current = self.head
        while current:
            elements.append(current.data)
            current = current.next
        return elements

    def reverse(self):
        """Реверсування однозв'язного списку"""
        prev = None
        current = self.head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev

    def merge_sort(self):
        """Сортування злиттям для однозв'язного списку"""
        if self.head is None or self.head.next is None:
            return

        self.head = self._merge_sort_recursive(self.head)

    def _merge_sort_recursive(self, head):
        """Рекурсивна функція для сортування злиттям"""
        if head is None or head.next is None:
            return head

        middle = self._get_middle(head)
        next_to_middle = middle.next
        middle.next = None

        left = self._merge_sort_recursive(head)
        right = self._merge_sort_recursive(next_to_middle)

        sorted_list = self._sorted_merge(left, right)
        return sorted_list

    def _get_middle(self, head):
        """Знаходження середнього елементу списку"""
        if head is None:
            return head

        slow = head
        fast = head.next

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        return slow

    def _sorted_merge(self, left, right):
        """Злиття двох відсортованих списків"""
        if left is None:
            return right
        if right is None:
            return left

        if left.data <= right.data:
            result = left
            result.next = self._sorted_merge(left.next, right)
        else:
            result = right
            result.next = self._sorted_merge(left, right.next)

        return result

    def merge_sorted_lists(self, other):
        """Об'єднання двох відсортованих списків в один"""
        merged = LinkedList()
        other_head = other.head if other else None
        merged.head = self._sorted_merge(self.head, other_head)
        return merged
