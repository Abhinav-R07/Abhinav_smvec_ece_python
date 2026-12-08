n = int(input())
largest = int(input())
second = None
for i in range(n - 1):
    num = int(input())
    if num > largest:
        second = largest
        largest = num
    elif num < largest:
        if second is None or num > second:
            second = num
if second is None:
    print("No second largest distinct number")
else:
    print(second)
