admission = input("Enter the patient category:")
match admission:
    case "critical":
        print("Critical patients")
    case "high priority":
        print("High priority patients")
    case "normal":
        print("Normal patients")
    case "general":
        print("General patients")
    case _:
        print("No patients")
