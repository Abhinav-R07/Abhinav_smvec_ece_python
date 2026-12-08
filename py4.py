a = input("Enter the number: ")
f = int(a)
b = len(a)
c = []
for i in range(0, b):
    d = int(a[i])
    e = d**b
    c.append(e)
add = sum(c)
print(add)
if add==f :
    print("It is a armstrong number")
else :
    print("Not a armstrong number")



digits = len(str(number))

total = 0

while number > 0:
    digit = number %10
    total += digit**digits
    number //= 10

if total == original:
    print("Armstrong number")

else:
    print("Not Armstrong number")
