#planet Gravity Constants
MERCURY_CONSTANT = 0.38
VENUS_CONSTANT = .91
MOON_CONSTANT = .165
MARS_CONSTANT = .38
JUPITER_CONSTANT = 2.34
SATURN_CONSTANT = .93
URANUS_CONSTANT = .92
NEPTUNE_CONSTANT = 1.12
PLUTO_CONSTANT = .066

#user input for name and weight
sUser_Name = input("Please enter your name here: ")
fUser_Weight = float(input("Please enter your weight here in lbs: "))

#weights on different planets
fMercury_Weight = MERCURY_CONSTANT * fUser_Weight
fVenus_Weight = VENUS_CONSTANT * fUser_Weight
fMoon_Weight = MOON_CONSTANT * fUser_Weight
fJupiter_Weight = JUPITER_CONSTANT * fUser_Weight
fSaturn_Weight = SATURN_CONSTANT * fUser_Weight
fUranus_Weight = URANUS_CONSTANT * fUser_Weight
fNeptune_Weight = NEPTUNE_CONSTANT * fUser_Weight
fPluto_Weight = PLUTO_CONSTANT * fUser_Weight

#output
print(f"\n{sUser_Name}, this is your weight on the Solar System's planets: \n")
print(f"{'Planet':<10} {'Weight (lbs)':>15}")
print(f"{'Mercury':<10} {fMercury_Weight:>10.2f}")
print(f"{'Venus':<10} {fVenus_Weight:>10.2f}")
print(f"{'Moon':<10} {fMoon_Weight:>10.2f}")
print(f"{'Jupiter':<10} {fJupiter_Weight:>10.2f}")
print(f"{'Saturn':<10} {fSaturn_Weight:>10.2f}")
print(f"{'Uranus':<10} {fUranus_Weight:>10.2f}")
print(f"{'Neptune':<10} {fNeptune_Weight:>10.2f}")
print(f"{'Pluto':<10} {fPluto_Weight:>10.2f}")

