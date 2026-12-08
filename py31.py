num1 = 10000
amount = int(input("Enter the amount:"))
if amount >= 500 and amount % 500 == 0:
    print("Withdrawal successful")
    num1 -= amount
    print(num1)
else:
    print("Only 500 notes are available")
