import json

import requests

url = "https://dummyjson.com/products"

try:
    # Extract product data from the REST API
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    # Convert the JSON response into Python objects
    data = response.json()
    products = data["products"]

    # Store the extracted records locally
    with open("output/products.json", "w") as file:
        json.dump(products, file, indent=4)

    print(f"Extracted {len(products)} products")

except requests.exceptions.RequestException as error:
    raise SystemExit(f"API request failed: {error}") from error
