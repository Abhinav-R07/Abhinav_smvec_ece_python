name = "programming"
char = "g"
if char in name:
    first = name.find(char)
    last = name.rfind(char)
    print("First Occurance: ",first)
    print("Last Occurance: ",last)
else:
    print("Character not found")
