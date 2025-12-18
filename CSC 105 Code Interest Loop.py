#Deposit Input to check positive and a float
fDeposit = 0
while fDeposit <= 0:
    try:
        fDeposit = float(input("Please enter your initial deposit: "))
        if fDeposit <= 0:
            print("Error: Deposit input was negative/zero. Please try again")
    except ValueError:
        print("Error: Input must be a positive numeric value. Please try again")

#Interest Rate Input to check positive and a float
fIR = 0
while fIR <= 0:
    try:
        fIR = float(input("Enter your interest rate without the % sign: "))
        if fIR <= 0:
            print("Error: Interest rate input was negative/zero. Please try again")
    except ValueError:
        print("Error:  Input must be a positive numeric value. Please try again")
fMIR = ((fIR/100)/12)

#Months Input to check positive and an integer
iMonths = 0
while iMonths <= 0:
    try:
        iMonths = int(input("Enter the number of compounding months: "))
        if iMonths <= 0:
            print("Error: Number of months input was negative/zero. Please try again")
    except ValueError:
        print("Error:  Input must be a positive numeric value. Please try again")

#Goal Input to check not negative and a float
fGoal = -1
while fGoal < 0:
    try:
        fGoal = float(input("Enter your goal: "))
        if fGoal < 0:
            print("Error: Goal input was negative. Please try again")
    except ValueError:
        print("Error:  Input must be positive or zero, and a numeric value. Please try again")

#Output formatting
print("\nMonth Number\t\tAccount Balance")
print("-------------------------------")

#Make Balance equal to Deposit, then continue adding Interest to Balance each month
fBalance = fDeposit
for month in range(1,iMonths + 1):
    fInterest = fBalance * fMIR
    fBalance += fInterest
    print(month, '\t\t', format(fBalance, '.2f'))

#Set Balance back to user's Deposit input and establish Month Count
fBalance = fDeposit
iMonthCount = 0

#Month Count is how many times the loop is processed until Balance = Goal
while fBalance < fGoal:
    fInterest = fBalance * fMIR
    fBalance += fInterest
    iMonthCount += 1
print("\nTo reach the goal ${0:.2f}, it will take {1:,} months" .format(fGoal,iMonthCount))
