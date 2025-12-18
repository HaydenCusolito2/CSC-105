#beginning comment
print("Hayden's Temperature Converter")

#user input for temp and scale
fTemp = float(input("Please enter a temperature: "))
sScale = input("What temperature scale did you use? (Only enter either C for Celsius or F for Fahrenheit): ")

#if statement based on scale and iTemp value
if sScale == "F":
    if fTemp > 212:
        print("Temp cannot be > 212")
    else:
        fCelsius = (5.0/9)*(fTemp - 32)
        print(f"The Celsius Equivalent is: {round(fCelsius, 1)}")
elif sScale == "C":
    if fTemp > 100:
        print("Temp cannot be > 100")
    else:
        fFahrenheit = ((9.0/5.0)*fTemp)+32
        print(f"The Fahrenheit Equivalent is: {round(fFahrenheit, 1)}")
else:
    print("Enter a F or C")