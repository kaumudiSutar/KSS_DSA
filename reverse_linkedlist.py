
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


# Function to reverse a linked list
def reverseLinkedList(head):
    prev = None
    current = head

    while current is not None:
        next_Node = current.next
        current.next = prev
        prev = current
        current = next_Node

    return prev


# Function to display the linked list
def display(head):
    current = head

    while current is not None:
        print(current.data, end=" -> ")
        current = current.next

    print("null")


# Create the linked list
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)
head.next.next.next = Node(40)

print("Original linked list:")
display(head)

head = reverseLinkedList(head)

print("Reversed linked list:")
display(head)
