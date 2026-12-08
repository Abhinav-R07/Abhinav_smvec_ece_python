n = int(input("Enter number of houses: "))
m = int(input("Enter the months to calculate: "))
total = 0
for i in range(1, n+1):
    print("House: ", i, "\n")
    for j in range(1, m+1):
        print("month ", j)
        unit = int(input())
        total += unit
    print("Total unit Consumed: ", total, "\n\n")
