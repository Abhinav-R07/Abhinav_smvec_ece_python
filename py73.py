n = abs(int(input("Enter the number: ")))
org = n
sum = 0
for i in range(n):
    digit = n%10
    sum += digit
    n //= 10
if org%sum == 0:
    print("The given number is Harshad Number")
else:
    print("The given number is not a harshad number")
