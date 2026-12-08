a = int(input("Enter the Mathematics: "))
b = int(input("Enter the Physics: "))
c = int(input("Enter the Chemistry: "))
d = (a + b + c)
if a >= 60:
    if b >= 50:
        if c >= 50:
            if d >= 180:
                print("Admission Granted")
            else:
                print("Total mark is less")
        else:
            print("Chemistry mark is less")
    else:
        print("Physics mark is less")
else:
    print("Maths mark is less")
