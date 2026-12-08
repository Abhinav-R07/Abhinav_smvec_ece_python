status = input("Enter the order status: ")
match status:
    case "Pending":
        print("Order is waiting for confirmation")
    case "Processing":
        print("Order is being prepared")
    case "Shipped":
        print("Order is on the way")
    case "Delivered":
        print("Order successfully delievered")
    case "Cancelled":
        print("Order canclled")
    case _:
        print("Invalid Status")
