a=[10,20,30,40,50]
smaller=a[0]
larger=a[0]
for i in a:
    if (i < smaller):
        smaller =i
    if (i > larger):
        larger = i
print("Smallest Number=",smaller)
print("largest number=",larger)


