class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at beginning
    def insert_begin(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    # Insert at end
    def insert_end(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        temp.next = new_node
        new_node.prev = temp

    # Insert at position (0-based indexing)
    def insert_at_pos(self, data, pos):
        if pos < 0:
            print("Invalid position!")
            return

        new_node = Node(data)

        if pos == 0:
            new_node.next = self.head

            if self.head is not None:
                self.head.prev = new_node

            self.head = new_node
            return

        temp = self.head
        count = 0

        while temp is not None and count < pos - 1:
            temp = temp.next
            count += 1

        if temp is None:
            print("Invalid position!")
            return

        new_node.next = temp.next
        new_node.prev = temp

        if temp.next is not None:
            temp.next.prev = new_node

        temp.next = new_node

    # Delete from beginning
    def delete_begin(self):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head
        self.head = self.head.next

        if self.head is not None:
            self.head.prev = None

        return temp.data

    # Delete from end
    def delete_end(self):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head

        if temp.next is None:
            self.head = None
            return temp.data

        while temp.next is not None:
            temp = temp.next

        temp.prev.next = None

        return temp.data

    # Delete at position (0-based indexing)
    def delete_at_pos(self, pos):
        if pos < 0 or self.head is None:
            print("Invalid position or empty list!")
            return

        temp = self.head

        if pos == 0:
            return self.delete_begin()

        count = 0

        while temp is not None and count < pos:
            temp = temp.next
            count += 1

        if temp is None:
            print("Invalid position!")
            return

        temp.prev.next = temp.next

        if temp.next is not None:
            temp.next.prev = temp.prev

        return temp.data

    # Display forward
    def display_forward(self):
        temp = self.head

        if temp is None:
            print("List is empty!")
            return

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    # Display backward
    def display_backward(self):
        if self.head is None:
            print("List is empty!")
            return

        temp = self.head

        while temp.next is not None:
            temp = temp.next

        while temp is not None:
            print(temp.data, end=" <-> ")
            temp = temp.prev

        print("None")


# Main program
dll = DoublyLinkedList()

dll.insert_begin(20)
dll.insert_begin(10)
dll.insert_end(30)
dll.insert_end(40)

print("Original List:")
dll.display_forward()

print("\nAfter inserting 25 at position 2:")
dll.insert_at_pos(25, 2)
dll.display_forward()

print("\nBackward Traversal:")
dll.display_backward()

print("\nDeleted from beginning:", dll.delete_begin())
print("Deleted from end:", dll.delete_end())

print("\nAfter deletion:")
dll.display_forward()

print("\nDeleted from position 1:", dll.delete_at_pos(1))

print("\nFinal List:")
dll.display_forward()
