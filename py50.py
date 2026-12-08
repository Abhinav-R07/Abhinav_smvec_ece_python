print("Restaurant Food Ordering System")
r = int(input("Enter the quantity of food:"))
x = input("Enter the Options:")
match x:
    case "Pizza":
        c = r * 250
        print("Total Bill: ", c)
    case "Burger":
        d = r * 120
        print("Total Bill: ", d)
    case "Sandwich":
        e = r * 100
        print("Total Bill: ", e)
    case "Pasta":
        f = r * 180
        print("Total Bill: ", f)
    case _:
        print("It is not available")
