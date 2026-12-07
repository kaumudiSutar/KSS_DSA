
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

    # If value is smaller, insert into left side
    if value < root.data:
        root.left = insert(root.left, value)

    # If value is greater, insert into right side
    elif value > root.data:
        root.right = insert(root.right, value)

    return root


# Function for Inorder Traversal
def inorder(root):
    if root:
        inorder(root.left)          # Visit left child
        print(root.data, end=" ")   # Print root node
        inorder(root.right)         # Visit right child


# Main program
root = None   # Initially tree is empty

# Values to insert into BST
values = [50, 30, 70, 20, 40, 60, 80]

# Insert each value into the tree
for value in values:
    root = insert(root, value)

# Display inorder traversal
print("Inorder Traversal:")
inorder(root)
