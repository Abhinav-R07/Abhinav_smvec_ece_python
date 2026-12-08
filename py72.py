n = int(input("Enter the number"))
freq = [0] * 10
if n == 0:
    freq[0] = 1
while n > 0:
    digit = n%10
    freq[digit] += 1
    n //= 10
for digit in range(10):
    if freq[digit] > 0:
        print(digit, ":", freq[digit])
