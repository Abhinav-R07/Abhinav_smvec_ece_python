a = input("Enter the word:")
result = ""
for ch in a:
    if ch not in result:
        result += ch
print(result)
