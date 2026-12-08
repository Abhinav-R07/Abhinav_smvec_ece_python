number = abs(int(input("Enter the value: ")))
largest = 0
smallest = 9
if number == 0:
    largest = 0
    smallest = 0
while number > 0:
    digit = number % 10
    if digit > largest:
        largest = digit
    if digit < smallest:
        smallest = digit
    number //= 10
print("Largest digit= ",largest)
print("Smallest digit= ", smallest)
