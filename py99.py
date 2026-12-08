"""
a = input("Enter the word:")
count = 0
b = []
for i in a:
    b.append(i)
print(b)
for j in b:
    if c[j] in c:
        count += 1
"""



word = input()
found  = False
for ch in word:
    if word.count(ch) == 1:
        print(ch)
        found = True
        break
if not found:
    print("No Unique Character")
        
    
