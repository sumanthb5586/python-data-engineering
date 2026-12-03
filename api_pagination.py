import json

import requests

url = "https://dummyjson.com/products"

all_products = []
limit = 30
skip = 0

while True:
    # Retrieve the next batch of products
    response = requests.get(
        url,
        params={"limit": limit, "skip": skip},
        timeout=30
    )
    response.raise_for_status()

    data = response.json()
    products = data["products"]

    all_products.extend(products)

    print(f"Retrieved {len(products)} products")

    # Stop when all available records are retrieved
    if len(all_products) >= data["total"]:
        break

    if not products:
        raise SystemExit("API returned an empty page before all products were retrieved")

    # Move to the next batch
    skip += limit

# Save the complete dataset
with open("output/products_full.json", "w") as file:
    json.dump(all_products, file, indent=4)

print(f"Total products extracted: {len(all_products)}")
