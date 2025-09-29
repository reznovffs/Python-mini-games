Weight = float(input("Please enter your Weight: "))

unit = input("Please choose your Unit (L or K)")

if unit == 'K':
    Weight = Weight * 2.205
    unit = 'LBS'

elif unit == 'L':
    Weight = Weight / 2.205
    unit = 'KGS'

else:
    print(f"{unit} is not a valid unit")

print(f"Your Weight is  {Weight} {unit}")

