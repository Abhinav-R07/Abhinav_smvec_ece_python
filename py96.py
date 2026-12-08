sentence = input()
count = 0
inside = False
for ch in sentence:
    if ch != " " and not inside:
        count += 1
        inside = True
    elif ch == " ":
        inside = False
print(count)
