
# Create a Node class
class Node:
    def __init__(self, data):
        self.data = data       # Store node value
        self.left = None       # Left child
        self.right = None      # Right child


# Function to insert values into BST
def insert(root, value):

    # If tree is empty, create a new node
    if root is None:
        return Node(value)

    # Insert smaller value on left side
    if value < root.data:
        root.left = insert(root.left, value)

    # Insert greater value on right side
    elif value > root.data:
        root.right = insert(root.right, value)

    return root


# Function to search an element
def search(root, key):

    # If tree is empty, element is not found
    if root is None:
        return False

    # Check if element is present
    if root.data == key:
        return True

    # Search on left side
    elif key < root.data:
        return search(root.left, key)

    # Search on right side
    else:
        return search(root.right, key)


# Main program
root = None   # Initially tree is empty

# Values to insert into BST
values = [50, 30, 70, 20, 40, 60, 80]

# Insert values into the tree
for value in values:
    root = insert(root, value)

# Element to search
key = 60

# Check whether element is found or not
if search(root, key):
    print("Element Found")
else:
    print("Element Not Found")
