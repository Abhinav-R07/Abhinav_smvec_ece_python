n = int(input())
target = int(input())
n = abs(n)
count = 0
if n == 0 and target == 0:
    count = 1
while n > 0:
    digit = n % 10
    if digit == target:
        count += 1
    n //= 10
print(count)
