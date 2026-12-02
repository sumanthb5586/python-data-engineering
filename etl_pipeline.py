import csv
import logging
import os

# Configure pipeline logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")

clean_orders = []
seen_ids = set()

# Extract records from the source CSV
with open("datasets/orders.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            order_id = row["order_id"]

            # Convert string values into numeric data types
            quantity = int(row["quantity"])
            price = float(row["price"])

            # Reject records with invalid quantity or price
            if quantity <= 0 or price <= 0:
                logging.warning(f"Invalid order: {order_id}")
                continue

            # Prevent duplicate orders from being processed
            if order_id in seen_ids:
                logging.warning(f"Duplicate order: {order_id}")
                continue

            # Transform and standardize the record
            row["customer"] = row["customer"].strip().title()
            row["product"] = row["product"].strip().upper()
            row["quantity"] = quantity
            row["price"] = price
            row["total_amount"] = quantity * price

            # Store the valid record and track its ID
            clean_orders.append(row)
            seen_ids.add(order_id)

        except ValueError:
            logging.warning(f"Missing or invalid data: {order_id}")

# Define the output dataset schema
columns = [
    "order_id", "customer", "product",
    "quantity", "price", "total_amount"
]

# Load the processed records into the destination CSV
os.makedirs("output", exist_ok=True)
with open("output/cleaned_orders.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(clean_orders)

logging.info(f"Successfully processed {len(clean_orders)} orders")
