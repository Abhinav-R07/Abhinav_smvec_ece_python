numbers = input("Enter the list: ").split()
for i in range(len(numbers)) :
    numbers[i] = int(numbers[i])
print("Original list: ", numbers)
i = 0
while i < len(numbers) - 1:
    temp = numbers[i]
    numbers[i] = numbers[i + 1]
    numbers[i + 1] = temp
    i += 2
print("Swapped List: ", numbers)
