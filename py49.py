a = input("Choose the data plan: ")
match a:
    case "plan1":
        print("1GB per day for 28 days")
    case "plan2":
        print("2GB per day for 28 days")
    case "plan3":
        print("3GB per day for 28 days")
    case _:
        print("Invalid plan")
