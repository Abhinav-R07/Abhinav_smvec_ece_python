mark = int(input("Enter the mark: "))
sports_input = input("Do you have a sports medal? (yes/no): ")
sports_medal = sports_input.lower() == "yes"
high_mark = mark >= 90
eligible = high_mark or sports_medal
print("High mark: ",high_mark)
print("Sports achievement: ",sports_medal)
print("Scholarship eligible: ", eligible)
