a, b, c = map(int,input().split())
total = a+b+c
if total%3 != 0:
    print(-1)
else:
    target = total // 3
    operation = (abs(a - target) + abs(b - target) + abs(c - target)) // 2
    print(operation)
    
