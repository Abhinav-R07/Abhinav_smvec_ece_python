start = int(input("Enter the number: "))
end = int(input("Enter the number: "))
found = False
for num in range(end, start-1,-1):
    temp = num
    rev = 0
    while temp > 0:
        digit = temp%10
        rev = rev*10 + digit
        temp //= 10
    if num == rev:
        print(num)
        found = True
        break
if not found:
    print("No Palindrome")
