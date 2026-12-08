n = input("Enter the word: ")
b = len(n)
count = 0
for i in n:
    if i in "aeiouAEIOU":
        count += 1
print("Vowels:",count)
print("Consonants:", b - count)
    
