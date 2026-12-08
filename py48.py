signal = input("Enter the signal colour:")
match signal:
    case "red":
        print("Stop")
    case "yellow":
        print("Ready")
    case "Green":
        print("Go")
    case _:
        print("Invalid input")
