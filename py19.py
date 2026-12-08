balance = 20000
deposit = int(input("Enter the amount to be deposited: "))
balance +=deposit
print("Total balance: ",balance)
withdraw = int(input("Enter the amount to be withdrawn: "))
balance -= withdraw
print("Current balance: ",balance)
fixed_deposit = int(input("Enter the year of FD: "))
balance *= fixed_deposit
print("Balance: ",balance)
installment = int(input("Enter the installment: "))
balance //= installment
print("Balance: ",balance)
