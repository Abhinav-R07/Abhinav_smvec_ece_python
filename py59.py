num = int(input("Enter the Number:"))
a = num
b = str(num)
while num>0:
    i = num%10
    print(i, end="")
    num //=10

n = int(input())
org = n
reverse = 0
while n > 0:
    digit = n%10
    reverse = reverse*10 + digit
    n //=0
    print(reverse)
if org == reverse:
    print("Palindrome")
else:
    print("Not plaindrome")
