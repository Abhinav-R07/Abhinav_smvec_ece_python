n = input("Enter the word: ")
b = n.upper()
count = 0
for i in b:
    if (i =='A' or i =='E' or i =='I' or i =='O' or i =='U'):
        count += 1
    
print(count)
"""
In the if statemtent we cal also give "aeiouAEIOU"
"""
