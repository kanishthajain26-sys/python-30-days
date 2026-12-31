
products = [
    {"name": "Laptop", "price": 50000, "category": "Electronics", "stock": 5},
    {"name": "Phone", "price": 25000, "category": "Electronics", "stock": 8},
    {"name": "Shoes", "price": 2000, "category": "Fashion", "stock": 10},
    {"name": "T-shirt", "price": 800, "category": "Fashion", "stock": 0},
    {"name": "Watch", "price": 3000, "category": "Accessories", "stock": 4},
    {"name": "Bag", "price": 1500, "category": "Accessories", "stock": 0},
    {"name": "Headphones", "price": 2500, "category": "Electronics", "stock": 6},
    {"name": "Jeans", "price": 1800, "category": "Fashion", "stock": 7}
]

print("\n----- ALL PRODUCTS -----")
print(f"{'Name':<15} {'Price':<10} {'Category':<15} {'Stock':<10}")

for product in products:
    print(
        f"{product['name']:<15} "
        f"{product['price']:<10} "
        f"{product['category']:<15} "
        f"{product['stock']:<10}"
    )


category = input("\nEnter category to search: ")

filtered_products = [
    product for product in products
    if product["category"].lower() == category.lower()
]

print("\n----- FILTERED PRODUCTS -----")

if filtered_products:
    for product in filtered_products:
        print(product)
else:
    print("No products found in this category.")


sorted_products = sorted(
    products,
    key=lambda product: product["price"]
)

print("\n----- PRODUCTS SORTED BY PRICE -----")

for product in sorted_products:
    print(product["name"], "-", product["price"])


out_of_stock = [
    product for product in products
    if product["stock"] == 0
]

print("\n----- OUT OF STOCK PRODUCTS -----")

if out_of_stock:
    for product in out_of_stock:
        print(product["name"])
else:
    print("All products are in stock.")


total_value = sum(
    product["price"] * product["stock"]
    for product in products
)

print("\nTotal Inventory Value: ₹", total_value)


grouped_products = {}

for product in products:
    category = product["category"]

    if category not in grouped_products:
        grouped_products[category] = []

    grouped_products[category].append(product)

print("\n----- PRODUCTS GROUPED BY CATEGORY -----")

for category, items in grouped_products.items():
    print("\nCategory:", category)

    for product in items:
        print("-", product["name"])
