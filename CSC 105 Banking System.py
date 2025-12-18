#PrompForInput function to make sure that the user inputs are greater than 0 and numeric values
def PromptForInput(prompt):
    while True:
        try:
            fAmount = float(input(prompt))
            if fAmount > 0:
                return fAmount
            else:
                print("Enter amount that is > 0")
        except ValueError:
            print("Enter amount that is > 0")

#Deposit function takes user input, makes that fAmount, then adds fAmount to fBalance
def Deposit(fBalance, lTransactions):
    fAmount = PromptForInput("Enter deposit amount: ")
    fBalance += fAmount
    lTransactions.append(f"Deposit     ${fAmount:,.2f}")
    print(f"Deposit successful! New Balance: ${fBalance:,.2f}")
    return fBalance

def Withdraw(fBalance, lTransactions):
    fAmount = PromptForInput("Enter withdrawal amount: ")
#makes sure that the request isn't more than the balance
    if fAmount > fBalance:
        print("Insufficient funds.")
    else:
#takes the amount out of balance and adds the transaction to the list
        fBalance -= fAmount
        lTransactions.append(f"Withdrawal  ${fAmount:,.2f}")
        print(f"Withdrawal successful! New balance: ${fBalance:,.2f}")
    return fBalance

#prints current value of fBalance
def CheckBalance(fBalance):
    print(f"Your current balance is: ${fBalance:,.2f}")

def TransactionHistory(lTransactions, fBalance):
    print("\n+-------------------------------+")
    print("| Transaction History           |")
    print("+-------------------------------+")
#t goes through each value of transaction, and line variable used to help me get the correct output with the lines and dashes
    for t in lTransactions:
        line = t
        while len(line) < 29:
            line = line + " "
        print("| " + line + " |")
    print("+-------------------------------+")
    print("Number of Transactions: " + str(len(lTransactions)))
    print("Ending Balance: $" + format(fBalance, ",.2f"))

#this function calculates interest based of current balance, if >0  used math below to calculate the interest and add to transactions
def InterestApplication(fBalance, lTransactions):
    if fBalance == 0:
        print("Balance is 0. No interest will be calculated.")
        return fBalance
    fRate = PromptForInput("Enter interest rate: ")
    fMonthlyRate = fRate / 100 / 12
    fInterest = fBalance * fMonthlyRate
    fBalance += fInterest
    lTransactions.append(f"Interest    ${fInterest:,.2f}")
    print(f"Interest applied: ${fInterest:,.2f}!     New Balance: ${fBalance:,.2f}")
    return fBalance

#this function creates a new files with my initials, writes output on file
def ProduceStatement(lTransactions):
    filename = "hcBankStatements.txt"

    with open(filename, "w") as file:
        file.write("Bank Statement\n")
        file.write("====================\n")

        if not lTransactions:
            file.write("No transactions recorded.\n")
        else:
            for t in lTransactions:
                file.write(t + "\n")

    print(f"Statement saved to {filename}")

def main():
#establishes variables to be changed by user input
    fBalance = 0.0
    lTransactions = []
    iUserChoice = 0
    print("Welcome to Hayden's Python Mini Banking System")
#six options for users to select from
    while iUserChoice != 6:
        print("\n1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Apply Interest")
        print("6. Exit")
#try statement makes sure that user input is a valid number
        try:
            iUserChoice = int(input("Choose an option (1-6): "))
        except ValueError:
            print("Please enter a valid menu number.")
            continue
#if statement to go to different functions based on input
        if iUserChoice == 1:
            fBalance = Deposit(fBalance, lTransactions)
        elif iUserChoice == 2:
            fBalance = Withdraw(fBalance, lTransactions)
        elif iUserChoice == 3:
            CheckBalance(fBalance)
        elif iUserChoice == 4:
            TransactionHistory(lTransactions, fBalance)
        elif iUserChoice == 5:
            fBalance = InterestApplication(fBalance, lTransactions)
        elif iUserChoice == 6:
            ProduceStatement(lTransactions)
            print("Thank you for using the banking system and Statement Generated. Goodbye!")
        else:
            print("Invalid choice. Please select 1-6.")

main()