
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Insert a node at the end
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new_node

    # Display the linked list
    def display(self):
        if self.head is None:
            print("Linked list is empty")
            return

        temp = self.head
        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    # Delete a node by value
    def delete(self, key):
        temp = self.head

        if temp is not None and temp.data == key:
            self.head = temp.next
            print(key, "deleted")
            return

        prev = None
        while temp is not None and temp.data != key:
            prev = temp
            temp = temp.next

        if temp is None:
            print(key, "not found")
            return

        prev.next = temp.next
        print(key, "deleted")


# Main program
ll = SinglyLinkedList()

ll.insert(10)
ll.insert(20)
ll.insert(30)

print("Singly Linked List:")
ll.display()

ll.delete(20)

print("After deletion:")
ll.display()

