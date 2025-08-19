#Python weight converter
weight = float(input("Enter a weight: "))
unit = input("Kilograms or Pounds? (K or P)?: ").upper()

if unit == "K":
    weight = round(weight * 2.205, 2)
    unit = "lbs."
    print(f"Your weight is {weight} {unit}")
elif unit == "P":
    weight = round(weight / 2.205, 2)
    unit ="kg"
    print(f"Your weight is {weight} {unit}")
else:
    print("Error")



