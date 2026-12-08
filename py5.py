a = int(input("Enter the num1: "))
b = int(input("Enter the num2: "))
x = abs(a)
y = abs(b)
while y != 0:
    x, y = y, x % y
gcd = x
if a == 0 or b == 0:
    lcm = 0
else:
    lcm = abs(a * b) // gcd

print("GCD: ",gcd)
print("LCM: ",lcm)
