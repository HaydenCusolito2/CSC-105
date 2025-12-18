#Prompts for user to enter name
sName = input("Please enter your name: ")

#Prompts for the test scores to be input
print("Please enter the four test scores only as whole, positive, numbers")
iTest_Score_1 = int(input("Enter test score one: "))
iTest_Score_2 = int(input("Enter test score two: "))
iTest_Score_3 = int(input("Enter test score three: "))
iTest_Score_4 = int(input("Enter test score four: "))

#Prompt of whether to drop the lowest test score
sLowest_Grade_Question = input("Would you like to drop the lowest grade (enter Y for yes and N for no): ")

#If statement to make sure that all values are > 0
if not iTest_Score_1 > 0 and iTest_Score_2 > 0 and iTest_Score_3 > 0 and iTest_Score_4 > 0:
    print("Test scores must be greater than 0")
    exit()

#If statement used to find which test score input is the lowest and drop it if needed, then calculate average
if sLowest_Grade_Question == "Y":
    if iTest_Score_1 < iTest_Score_2 and iTest_Score_1 < iTest_Score_3 and iTest_Score_1 < iTest_Score_4:
        fAverage = float((iTest_Score_2 + iTest_Score_3 + iTest_Score_4)/3)
    elif iTest_Score_2 < iTest_Score_1 and iTest_Score_2 < iTest_Score_3 and iTest_Score_2 < iTest_Score_4:
        fAverage = float((iTest_Score_1 + iTest_Score_3 + iTest_Score_4)/3)
    elif iTest_Score_3 < iTest_Score_1 and iTest_Score_3 < iTest_Score_2 and iTest_Score_3 < iTest_Score_4:
        fAverage = float((iTest_Score_1 + iTest_Score_2 + iTest_Score_4)/3)
    else:
        fAverage = float((iTest_Score_1 + iTest_Score_2 + iTest_Score_3)/3)
elif sLowest_Grade_Question == "N":
    fAverage = float((iTest_Score_1 + iTest_Score_2 + iTest_Score_3 + iTest_Score_4)/4)
else:
    print("Enter Y or N to Drop the Lowest Grade")
    exit()

#If function to calculate the letter grade and assign it to sLetter variable
if fAverage >= 97.0:
    sLetter = "A+"
elif fAverage >= 94.0:
    sLetter = "A"
elif fAverage >= 90.0:
    sLetter = "A-"
elif fAverage >= 87.0:
    sLetter = "B+"
elif fAverage >= 84.0:
    sLetter = "B"
elif fAverage >= 80.0:
    sLetter = "B-"
elif fAverage >= 77.0:
    sLetter = "C+"
elif fAverage >= 74.0:
    sLetter = "C"
elif fAverage >= 70.0:
    sLetter = "C-"
elif fAverage >= 67.0:
    sLetter = "D+"
elif fAverage >= 64.0:
    sLetter = "D"
elif fAverage >= 60.0:
    sLetter = "D-"
else:
    sLetter = "F"

#Output including name, average grade, and letter grade
print(f"{sName}, your average number grade is {round(fAverage,1)} and your average letter grade is {sLetter}")