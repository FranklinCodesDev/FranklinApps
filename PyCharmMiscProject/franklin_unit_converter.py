print("Franklin's Unit Converter")
value = float(input("Enter the value: "))
unit = input("From (km/mi/kg/lbs): ").lower()
if unit == "km":
    miles = value * 0.621371
    print(f"{value} km = {miles:.2f} miles")
elif unit == "mi":
    km = value / 0.621371
    print(f"{value} mi = {km:.2f} km")
elif unit == "kg":
    lbs = value * 2.20462
    print(f"{value} kg = {lbs:.2f} lbs")
elif unit == "lbs":
    kg = value / 2.20462
    print(f"{value} lbs = {kg:.2f} kg")