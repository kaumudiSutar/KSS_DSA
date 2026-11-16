n=6
sum=0
for i in range(1,n-1):
    if n%i==0:
      sum=sum+i
if sum==n:
    print("no is perfect no")
else:
    print("the no is not perfect")