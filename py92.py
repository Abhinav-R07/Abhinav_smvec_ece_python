n = int(input("Enter the no. of teams:"))
m = int(input("Enter the matches played:"))
total = 0
for i in range(1, n+1):
    print("Team:", i, "\n")
    for j in range(1, m+1):
        print("Matches:",j)
        points = int(input())
        total += points
    print("Total Points: ", total, "\n\n")
        
