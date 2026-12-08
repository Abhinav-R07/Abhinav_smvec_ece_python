unit = int(input("Enter the units:"))
a = unit <= 100 and unit*2
x, re  = (unit >= 100 and 100*2), unit -100
y, re = (re >= 100 and 100*3), re - 100
z = re >=0 and re*5
print("Total Electricity bill:",a+x+y+z)
