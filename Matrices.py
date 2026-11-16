r = int(input("Enter number of rows: "))
c= int(input("Enter number of columns: "))
print("Enter elements of Matrix A:")
A = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input(f"A[{i}][{j}]: ")))
    A.append(row)
print("Enter elements of Matrix B:")
B = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input(f"B[{i}][{j}]: ")))
    B.append(row)
C = []
for i in range(r):
    row = []
    for j in range(c):
        row.append(A[i][j] + B[i][j])
    C.append(row)
print("Sum of the two matrices:")
for row in C:
    print(row)
