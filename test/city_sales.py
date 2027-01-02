agents = [
    {"name": "Asha", "city": "Pune", "sales": 300},
    {"name": "Ravi", "city": "Delhi", "sales": 450},
    {"name": "Neha", "city": "Pune", "sales": 250}
]

city_sales = {}

for agent in agents:
    city = agent["city"]
    sales = agent["sales"]

    if city in city_sales:
        city_sales[city] += sales
    else:
        city_sales[city] = sales

print("Total Sales:")

for city, total in city_sales.items():
    print(city, ":", total)

highest_city = max(city_sales, key=city_sales.get)

print("Highest Sales City:", highest_city)
print("Total:", city_sales[highest_city])