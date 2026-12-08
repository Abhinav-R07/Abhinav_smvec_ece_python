unit = int(input("Enter the unit consumed: "))
if unit <= 100:
    print("Low Consumption")
elif 100 < unit <= 300:
    print("Normal Consumption")
elif 300 < unit <= 500:
    print("High Consumption")
else:
    prinr("Excessive Consumption")
