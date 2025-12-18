#Used this part from a previous assignment
def getFloatInput(sInput):
    fInput = 0
    while fInput <= 0:
        try:
            fInput = float(input(sInput))
            if fInput <= 0:
                print("Inputted value must be a non-zero positive value, try again")
        except ValueError:
            print("Inputted value must be a non-zero positive value, try again")
    return fInput

#getMedian function to calculate the median
def getMedian(fInput):
    n = len(fInput)
    if n % 2 == 0:
        iMiddle1 = n // 2 - 1
        iMiddle2 = n // 2
        fMedian = (fInput[iMiddle1] + fInput[iMiddle2]) / 2
    else:
        iMiddle = n // 2
        fMedian = fInput[iMiddle]
    return fMedian


def main():
    # need to establish list first
    fPropertyValueList = []

    # set sAddAnother to Y to begin so it will run the while function
    sAddAnother = "Y"

    while sAddAnother == "Y" or sAddAnother == "y":
        fPropertyValue = getFloatInput("Enter property sales value: ")
        fPropertyValueList.append(fPropertyValue)

        # prompt to continue entering values or not
        sAddAnother = input("Enter another value Y or N: ")

        # add code to catch wrong input
        while (
            sAddAnother != "Y"
            and sAddAnother != "y"
            and sAddAnother != "N"
            and sAddAnother != "n"
        ):
            sAddAnother = input("Please only enter Y or N: ")

#sort list to put it in correct order
    fPropertyValueList.sort()

#code to print out each property in correct format
    i = 0
    iPropertyNumber = 1
    while i < len(fPropertyValueList):
        print("Property " + str(iPropertyNumber) + ": $" + "{:,.2f}".format(fPropertyValueList[i]))
        i += 1
        iPropertyNumber += 1

#code for all of the outputs
    fMin = min(fPropertyValueList)
    print("Minimum: $" + "{:,.2f}".format(fMin))

    fMax = max(fPropertyValueList)
    print("Maximum: $" + "{:,.2f}".format(fMax))

    fSum = sum(fPropertyValueList)
    print("Total:   $" + "{:,.2f}".format(fSum))

    fAverage = fSum / len(fPropertyValueList)
    print("Average: $" + "{:,.2f}".format(fAverage))

    fMedian = getMedian(fPropertyValueList)
    print("Median: $" + "{:,.2f}".format(fMedian))

    fCommission = fSum * 0.03
    print("Commission: $" + "{:,.2f}".format(fCommission))


main()