r = int(input())
c = int(input())
seat = 1
for i in range(r):
    for j in range(c):
        print(seat,end=" ")
        seat += 1
    print()
