number = abs(int(input("Enter the value = ")))
frequency = [0]*10
if number == 0:
    frequency[0] = 1
while number > 0:
    digit = number%10
    frequency[digit] += 1
    number //= 10
for digit in range(10):
    if frequency[digit] > 0:
        print(digit, ":", frequency[digit])
