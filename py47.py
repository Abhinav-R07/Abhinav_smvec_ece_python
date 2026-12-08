balance = 10000
a = int(input("Enter the amount:"))
if(a>0):
    if(a%100 == 0):
        if(a<balance):
            if(balance - a)>=1000:
                print("Amount withdrawn successfully")
            else:
                print("Minimum balance is not found")
        else:
            print("Insufficient balance")
    else:
        print("Only 100 notes are available")
else:
    print("Amount can't be negative")
