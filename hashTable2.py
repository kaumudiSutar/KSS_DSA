
# Create hash table of size 5
size = 5
ht = [-1] * size

# Function to insert elements
def insert(key):
    index = key % size  # Calculate hash index

    # Check collision
    while ht[index] != -1:
        index = (index + 1) % size  # Move to next index

    ht[index] = key  # Insert element

# Function to display hash table
def display():
    for i in range(size):
        print(i, ":", ht[i])  # Print index and value

# Main program
insert(10)  # Insert 10
insert(20)  # Insert 20

insert(15)  # Insert 15
insert(25)  # Insert 25

display()  # Display hash table
