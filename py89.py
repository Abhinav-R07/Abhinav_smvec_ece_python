a = int(input())
b = int(input())
for i in range(1,a+1):
    print("Table: ",i)
    for j in range(1,b+1):
        print(i, "x", j, "=", i*j)
    print()
