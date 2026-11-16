arr = [[1, 2, 3], [4, 5, 6]]

for i in range(2):
    for j in range(3):
        b = arr[i][j]
        
        fact = 1
        for k in range(1, b + 1):
            fact = fact * k
        
        arr[i][j] = fact

print(arr)
