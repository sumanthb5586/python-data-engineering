import csv
import json

# Read the cleaned CSV records
with open("output/cleaned_orders.csv", "r") as file:
    orders = list(csv.DictReader(file))

# Convert numeric fields to preserve their data types
for order in orders:
    order["quantity"] = int(order["quantity"])
    order["price"] = float(order["price"])
    order["total_amount"] = float(order["total_amount"])

# Write records into JSON format
with open("output/orders.json", "w") as file:
    json.dump(orders, file, indent=4)

# Read and display JSON records
with open("output/orders.json", "r") as file:
    data = json.load(file)

print(data)