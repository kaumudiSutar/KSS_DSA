n=int(input("enter the number for the series= "))
a=0
b=1
for i in range(1,n+1):
    print(a,end="")
    c=a+b
    a=b
    b=c
