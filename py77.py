n = int(input("Enter the number:"))
candidate = n + 1
while True:
    temp = candidate
    rev = 0
    while temp > 0:
        digit = temp % 10
        rev = rev * 10 + digit
        temp //= 10
    if candidate == rev:
        print(candidate)
        break
    candidate += 1
