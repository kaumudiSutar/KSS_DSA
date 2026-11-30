
# Function for Quick Sort
def quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[0]  # Select first element as pivot

    left = [x for x in arr[1:] if x <= pivot]
    right = [x for x in arr[1:] if x > pivot]

    return quicksort(left) + [pivot] + quicksort(right)


# Main program
arr = [5, 2, 8, 1, 9, 3]

print("Original array:", arr)

result = quicksort(arr)

print("Sorted array:", result)
