
SIZE = 10
hashTable = [-1] * SIZE

# Insert element
def insert(key):
    index = key % SIZE
    start = index

    while hashTable[index] != -1:
        index = (index + 1) % SIZE

        if index == start:
            print("Hash Table is Full!")
            return

    hashTable[index] = key
    print(key, "inserted at index", index)


# Search element
def search(key):
    index = key % SIZE
    start = index

    while hashTable[index] != -1:
        if hashTable[index] == key:
            print(key, "found at index", index)
            return

        index = (index + 1) % SIZE

        if index == start:
            break

    print(key, "not found")


# Display hash table
def display():
    print("\nHash Table:")
    for i in range(SIZE):
        print(i, "-->", hashTable[i])


# Main program
insert(10)
insert(20)
insert(30)
insert(25)
insert(35)

display()

search(25)
search(50)
