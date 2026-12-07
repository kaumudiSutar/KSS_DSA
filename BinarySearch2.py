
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


# Find minimum value node
def find_min(root):

    # Move to the leftmost node
    while root.left is not None:
        root = root.left

    return root


# Function to delete a node
def delete(root, key):

    # If tree is empty
    if root is None:
        return root

    # Search for the value on left side
    if key < root.data:
        root.left = delete(root.left, key)

    # Search for the value on right side
    elif key > root.data:
        root.right = delete(root.right, key)

    else:
        # Case 1: Node has no child
        if root.left is None and root.right is None:
            return None

        # Case 2: Node has only right child
        elif root.left is None:
            return root.right

        # Case 2: Node has only left child
        elif root.right is None:
            return root.left

        # Case 3: Node has two children
        # Find minimum value in right subtree
        temp = find_min(root.right)

        # Replace node value with minimum value
        root.data = temp.data

        # Delete the duplicate node
        root.right = delete(root.right, temp.data)

    return root


# Function for Inorder Traversal
def inorder(root):
    if root:
        inorder(root.left)          # Visit left child
        print(root.data, end=" ")   # Print root node
        inorder(root.right)         # Visit right child


# Main program
root = None   # Initially tree is empty

# Insert values into BST
for value in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, value)

# Display tree before deletion
print("Before Deletion:")
inorder(root)

# Delete node 50
root = delete(root, 50)

# Display tree after deletion
print("\nAfter Deletion:")
inorder(root)
