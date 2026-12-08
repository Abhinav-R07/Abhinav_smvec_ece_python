a = int(input("Enter the num1:"))
b = int(input("Enter the num2:"))
x = abs(a)
y = abs(b)
while y != 0:
    x, y = y, x%y
gcd = x
print("Co-prime:", x==1)
