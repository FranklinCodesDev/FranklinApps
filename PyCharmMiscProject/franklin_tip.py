print("Franklin's Tip Calculator")
bill = float(input("Enter bill amount (₹): "))
tip_percent = float(input("Tip % (e.g., 15): "))
tip = bill * (tip_percent / 100)
total = bill + tip
print(f"Tip: ₹{tip:.2f}, Total: ₹{total:.2f}")