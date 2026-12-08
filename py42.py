a = input("Do you have Hall Ticket(Yes/No):")
b = int(input("Do you have attendance percentage:"))
c = input("Do you have ID card(Yes/No):")
if(a == "Yes"):
    if(b >= 75):
        if(c == "Yes"):
            print("Permitted for exam")
        else:
            print("Bring the ID")
    else:
        print("Attendance is low")
else:
    print("Bring your Hallticket")
            
