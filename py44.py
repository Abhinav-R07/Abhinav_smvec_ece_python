a = input("Enter the options:")
match a:
    case "home":
        print("Home page navigated")
    case "searchbar":
        print("Search bar navigated")
    case "Reels":
        print("Reels page")
    case "Profile":
        print("Profile page")
    case _:
        print("Screen not found")
