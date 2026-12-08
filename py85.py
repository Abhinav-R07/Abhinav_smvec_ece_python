income = int(input("Enter the income: "))
items = []
costs = []
while True:
    item = input("Enter item name: ")
    if item == "Done":
        break
    else:
        cost = int(input("Enter the cost of the item: "))
        items.append(item)
        costs.append(cost)
total = sum(costs)
net_savings = income - total
print("Income and Expense Report")
print("-------------------------")
print("Total Income: ", income)
print("Total Expenditure: ", total)
print("Net Savings: ",net_savings)
a = len(items)
print("Expense Breakdown: ")
for i in range(a):
    print(items[i]," : ",costs[i])
        
        
        
