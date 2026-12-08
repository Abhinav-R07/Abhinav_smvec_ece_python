amount = int(input("Enter the amount:"))
if (amount>=10000):
    a = amount*(20/100)
    b = amount - a
    print("Discount offer:",b)
elif(5000<amount<10000):
    c = amount*(10/100)
    d = amount - c
    print("Discount offer:",d)
elif(2000<amount<5000):
    e = amount*(5/100)
    f = amount - e
    print("Discount offer:",f)
else:
    print("No discount")
