a = 12
c = 18
print("Enter the 1st num: ", bin(a))
print("Enter the 2nd num: ", bin(c))
a1 = a & c
a2 = a | c
a3 = ~a
a4 = a ^ c
a5 = a >> 2
a6 = a << 2
print("Binary 1: ",a)
print("Binary 2: ",c)
print("AND: ",bin(a1))
print("OR: ",bin(a2))
print("XOR: ",bin(a3))
print("NOT: ",bin(a4))
print("LEFT SHIFT:",bin(a5))
print("RIGHT SHIFT: ",bin(a6))
