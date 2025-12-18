import math

#function to make inputs floats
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

#Some of the following functions could be combined, but it seems like instructions want individual functions
#function to find gallons of paint
def getGallonsOfPaint(squareFeet, feetPerGallon):
    gallons = squareFeet/feetPerGallon
    return math.ceil(gallons)

#function to find the labor hours
def getLaborHours(laborHoursPerGallon, totalGallons):
    return laborHoursPerGallon * totalGallons

#function to find the labor cost
def getLaborCost(laborHours, laborChargePerHour):
    return laborHours * laborChargePerHour

#function to find the paint cost
def getPaintCost(totalGallons, paintPrice):
    return totalGallons * paintPrice

#function to find the state sales tax
def getSalesTax(state):
    if state == "CT" or state == "VT":
        return 0.06
    elif state == "MA":
        return 0.0625
    elif state == "ME":
        return 0.085
    elif state == "RI":
        return .07
    else:
        return 0.0

#function that calculates taxAmount and totalCost while also displaying the output
def showCostEstimate(totalGallons, laborHours, paintCost, laborCost, salesTaxRate):
    taxAmount = (paintCost + laborCost) * salesTaxRate
    totalCost = paintCost + laborCost + taxAmount

    print("\n----- Paint Job Estimate -----")
    print("Gallons of Paint: ", totalGallons)
    print("Hours of Labor: ", round(laborHours, 2))
    print("Paint Charges: $", round(paintCost, 2))
    print("Labor Charges: $", round(laborCost, 2))
    print("Sales Tax: $", round(taxAmount, 2))
    print("Total Cost: $", round(totalCost, 2))

#adds the data to a file
    fOutputFile = open("PaintJobOutput.txt", "w")
    fOutputFile.write("\n----- Paint Job Estimate -----\n")
    fOutputFile.write("Gallons of Paint: " + str(totalGallons) + "\n")
    fOutputFile.write("Hours of Labor: " + str(round(laborHours, 2)) + "\n")
    fOutputFile.write("Paint Charges: $" + str(round(paintCost, 2)) + "\n")
    fOutputFile.write("Labor Charges: $" + str(round(laborCost, 2)) + "\n")
    fOutputFile.write("Sales Tax: $" + str(round(taxAmount, 2)) + "\n")
    fOutputFile.write("Total Cost: $" + str(round(totalCost, 2)) + "\n")
    fOutputFile.close()

#main function
def main():
    fSQF = getFloatInput("Enter wall space in square feet: ")
    fPaintPrice = getFloatInput("Enter paint price per gallon: ")
    fFPG = getFloatInput("Enter feet per gallon: ")
    fLHG = getFloatInput("How many labor hours per gallon: ")
    fPLH = getFloatInput("Labor charge per hour: ")
    sState = input("State job is in: ")

    ftotalGallons = getGallonsOfPaint(fSQF,fFPG)
    flaborHours = getValue(fLHG, ftotalGallons)
    flaborCost = getValue(flaborHours, fPLH)
    fpaintCost = getValue(ftotalGallons, fPaintPrice)
    ftaxRate = getSalesTax(sState)

    showCostEstimate(ftotalGallons, flaborHours, fpaintCost, flaborCost, ftaxRate)

main()



