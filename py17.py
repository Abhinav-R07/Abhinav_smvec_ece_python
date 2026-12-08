entered_percentage = int(input("Enter the percentage: "))
received_medal = int(input("Enter the no. of medals: "))
percentage_correct = entered_percentage >= 80
medal_correct = received_medal >= 2
college_admission = percentage_correct or medal_correct
print("Percentage: ", percentage_correct)
print("Medal: ", medal_correct)
print("College admission: ", college_admission)
