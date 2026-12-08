n = int(input())
m = int(input())
for i in range(n):
    total = 0
    print("Student: ",i+1)
    for j in range(m):
        marks = int(input())
        total += marks
    average = total/m
    print("Total Marks: ",total)
    print("Average: ",average)
