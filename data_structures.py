class Node:
    """Single node for linked-list queues."""

    def __init__(self, data, sort_key=None):
        self.data = data
        self.sort_key = sort_key
        self.next = None


class LinkedQueue:
    """First-In, First-Out (FIFO) Queue built with a singly linked list."""

    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def is_empty(self):
        return self.front is None

    def size(self):
        return self.count

    def enqueue(self, item):
        new_node = Node(item)
        if self.rear is None:
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            return None
        removed_data = self.front.data
        self.front = self.front.next
        if self.front is None:
            self.rear = None
        self.count -= 1
        return removed_data

    def peek(self):
        if self.is_empty():
            return None
        return self.front.data


class LinkedPriorityQueue:
    """Min-Priority Queue built with a sorted singly linked list (lower key = higher urgency)."""

    def __init__(self):
        self.head = None
        self.count = 0

    def is_empty(self):
        return self.head is None

    def size(self):
        return self.count

    def enqueue(self, item, sort_key):
        new_node = Node(item, sort_key)
        if self.head is None or sort_key < self.head.sort_key:
            new_node.next = self.head
            self.head = new_node
        else:
            current = self.head
            while current.next is not None and current.next.sort_key <= sort_key:
                current = current.next
            new_node.next = current.next
            current.next = new_node
        self.count += 1

    def dequeue(self):
        if self.is_empty():
            return None
        removed_data = self.head.data
        self.head = self.head.next
        self.count -= 1
        return removed_data

    def peek(self):
        if self.is_empty():
            return None
        return self.head.data