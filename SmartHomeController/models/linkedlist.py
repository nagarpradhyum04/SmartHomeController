class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class ActivityLinkedList:

    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head

        while current.next:
            current = current.next

        current.next = new_node

    def to_list(self):

        activities = []

        current = self.head

        while current:
            activities.append(current.data)
            current = current.next

        return activities