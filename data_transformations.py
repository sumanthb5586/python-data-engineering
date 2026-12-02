import csv

with open("datasets/orders.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        try:
            # Convert numeric fields
            row["quantity"] = int(row["quantity"])
            row["price"] = float(row["price"])

            if row["quantity"] <= 0 or row["price"] <= 0:
                continue

            # Standardize text fields
            row["customer"] = row["customer"].strip().title()
            row["product"] = row["product"].strip().upper()

            # Create a calculated column
            row["total_amount"] = row["quantity"] * row["price"]

            print(row)

        except ValueError:
            continue
