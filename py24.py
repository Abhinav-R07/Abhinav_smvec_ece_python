a = int(input("Enter the year: "))
print(("Not a leap year","Leap year") [a%4 == 0 or a%400 == 0 and a%100 !=0])
