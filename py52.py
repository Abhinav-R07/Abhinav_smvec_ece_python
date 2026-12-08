a = 1234
x = int(input("Enter the PIN: "))
b = str(x)
if (len(b) == 4):
    if (x == a):
        print("Access Granted")
    else:
        print("Incorrect PIN")
else:
    print("Invalid PIN format")
