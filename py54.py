rate = int(input("Enter the rating: "))
match rate:
    case 5:
        print("Excellent")
    case 4:
        print("Very Good")
    case 3:
        print("Good")
    case 2:
        print("Average")
    case 1:
        print("Poor")
    case _:
        print("Invalid Rating")
