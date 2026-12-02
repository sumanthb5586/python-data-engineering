import csv

clean_orders = []
seen_ids = set()

with open("datasets/orders.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            order_id = row["order_id"]
            quantity = int(row["quantity"])
            price = float(row["price"])

            # Reject invalid records
            if quantity <= 0 or price <= 0:
                continue

            # Remove duplicate orders
            if order_id in seen_ids:
                continue

            clean_orders.append(row)
            seen_ids.add(order_id)

        except ValueError:
            # Skip missing or invalid numeric values
            continue

# Display cleaned records
for order in clean_orders:
    print(order)

print(f"Valid records: {len(clean_orders)}")
