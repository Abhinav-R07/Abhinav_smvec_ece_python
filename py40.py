ticket_amt = int(input("Enter the amount:"))
if(ticket_amt == 18000):
    print("Premium slot confirmed")
elif(ticket_amt == 10000):
    print("Diamond slot confirmed")
elif(ticket_amt == 7500):
    print("Platinum slot confirmed")
elif(ticket_amt == 5000):
    print("Gold slot confirmed")
elif(ticket_amt == 2000):
    print("Silver slot confirmed")
else:
    print("Free entry")
