class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, value):
        new_node = Node(value)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def __iter__(self):
        current = self.head
        while current:
            yield current.value
            current = current.next

    def __len__(self):
        return sum(1 for _ in self)

    def __contains__(self, value):
        return any(v == value for v in self)

    def __repr__(self):
        if not self.head:
            return "empty"
        return " -> ".join(str(v) for v in self)


lst = LinkedList()
print(lst)
for v in (1, 2, 3):
    lst.append(v)
print(lst)
print(len(lst), 2 in lst, 9 in lst)
print([v * 10 for v in lst])
