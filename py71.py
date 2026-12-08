n = int(input("Enter the number: "))
result = 0
place = 1
while n > 0:
    digit = n%10
    if digit != 0:
        result = digit*place+result
        place *= 10
    n //=10
print(result)
