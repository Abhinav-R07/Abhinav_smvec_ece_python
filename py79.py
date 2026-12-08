for i in range(1, 4):
    for j in range(1, i+1):
        print(i, end=" ")
    print()


for i in range(1, 6):
    for j in range(1, i+1):
        print("*", end=" ")
    print()


for i in range(1, 5):
    for j in range(1, i+1):
        print(j, end=" ")
    print()

n = int(input())
for i in range(1, n+1):
    for j in range(n - i):
        print(" ", end= " ")
    for j in range(i):
        print("*", end= " ")
    print()



n = 5
for i in range(n):
    for j in range(n):
        if j >= i:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


