n = int(input("Enter a number: "))

square = n * n
print("Square of",n,"is",square)

if str(square).endswith(str(n)):
    print("Automorphic number")
else:
    print("Not an automorphic number")
