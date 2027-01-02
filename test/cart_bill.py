prices = {
    "Bulb": 120,
    "Lantern": 900
}

cart = [
    ("Bulb", 3),
    ("Fan", 1),
    ("Lantern", 2)
]

total_bill = 0

for item, quantity in cart:
    price = prices.get(item)

    if price is None:
        print(item, "- Price not found")
        continue

    amount = price * quantity
    total_bill += amount

    print(item, "Quantity:", quantity, "Amount:", amount)

print("Total Bill:", total_bill)