units = int(input("Enter electricity units: "))

if units < 0:
    print("Invalid units")

elif units <= 100:
    bill = units * 5
    print(f"Electricity bill: ₹{bill:.2f}")

elif units <= 200:
    bill = (100 * 5) + ((units - 100) * 7)
    print(f"Electricity bill: ₹{bill:.2f}")

else:
    bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
    print(f"Electricity bill: ₹{bill:.2f}")