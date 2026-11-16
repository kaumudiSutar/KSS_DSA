n=121
original=n
reverse=0
while n>0:
    digit=n%10
    reverse=reverse*10+digit
    n=n //10
if reverse==original:
    print("the no is palindrome")
else:
    print("the no is not palindrome")