a = input("Enter the number")
b = len(a)
c = []
for i in range (0,b):
    d =  int(a[i])
    c.append(d)
max_digit = max(c)
min_digit = min(c)
print("Maximum : ", max_digit)
print("Minimum : ", min_digit)
print(c)

