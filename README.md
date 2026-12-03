<div align="center">

# Python Data Engineering

<p><strong>CSV INGESTION · DATA CLEANING · TRANSFORMATION · ETL · JSON · PARQUET · REST APIs</strong></p>

<img src="https://img.shields.io/badge/Python-1E293B?style=for-the-badge&logo=python&logoColor=60A5FA" alt="Python" />
<img src="https://img.shields.io/badge/CSV-1E293B?style=for-the-badge&logo=files&logoColor=60A5FA" alt="CSV" />
<img src="https://img.shields.io/badge/ETL-1E293B?style=for-the-badge&logo=apacheairflow&logoColor=60A5FA" alt="ETL" />

</div>

---

## Overview

A focused set of Python standard-library scripts (`csv`, `logging`, `os`) demonstrating structured CSV ingestion, record validation, deduplication, field standardization, and end-to-end ETL output generation.

The repository also exports cleaned orders to JSON and Snappy-compressed Parquet. Two REST API scripts fetch the first page and the full product catalog from DummyJSON.

## Repository Structure

```text
python-data-engineering/
├── .gitignore
├── README.md
├── requirements.txt
├── api_ingestion.py
├── api_pagination.py
├── csv_reading.py
├── data_cleaning.py
├── data_transformations.py
├── etl_pipeline.py
├── json_processing.py
├── parquet_processing.py
├── datasets/
│   └── orders.csv
└── output/
    ├── cleaned_orders.csv
    ├── orders.json
    ├── orders.parquet
    ├── products.json
    └── products_full.json
```

## Scripts

| Script | Purpose |
| :--- | :--- |
| `csv_reading.py` | Reads `datasets/orders.csv` using `csv.DictReader` and prints all 8 raw records. |
| `data_cleaning.py` | Validates numeric types (`quantity`, `price`), filters non-positive values, deduplicates by `order_id`, and reports valid record count. |
| `data_transformations.py` | Converts numeric types, filters non-positive values, normalizes `customer` (title case) and `product` (uppercase), and computes `total_amount`. |
| `etl_pipeline.py` | Runs extract, validate, deduplicate, transform, and load steps with `logging`, writing the cleaned dataset to `output/cleaned_orders.csv`. |
| `json_processing.py` | Converts the cleaned CSV to JSON, preserving numeric quantities and amounts, then reads the file back. |
| `parquet_processing.py` | Uses PyArrow to write Snappy-compressed Parquet, then reads back the records and prints the schema. |
| `api_ingestion.py` | Uses Requests to fetch the default product page from DummyJSON and saves the products as JSON. |
| `api_pagination.py` | Fetches products in batches of 30 with `limit` and `skip`, then saves the combined results as JSON. |

## Execution

Run any script from the repository root:

```bash
python3 csv_reading.py
python3 data_cleaning.py
python3 data_transformations.py
python3 etl_pipeline.py
```

If using the local virtual environment:

```bash
.venv/bin/python etl_pipeline.py
```

To run the new scripts, create or activate a virtual environment and install the dependencies from the repository root. The API scripts need internet access to [DummyJSON](https://dummyjson.com/products).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python etl_pipeline.py
python json_processing.py
python parquet_processing.py
python api_ingestion.py
python api_pagination.py
```

## Verified ETL Results

Running `etl_pipeline.py` against `datasets/orders.csv` (8 raw rows) produces the following log output and writes 5 cleaned records to `output/cleaned_orders.csv`:

```text
WARNING: Invalid order: 106
WARNING: Missing or invalid data: 107
WARNING: Duplicate order: 101
INFO: Successfully processed 5 orders
```

| order_id | customer | product | quantity | price | total_amount |
| :--- | :--- | :--- | ---: | ---: | ---: |
| 101 | John | LAPTOP | 1 | 800.0 | 800.0 |
| 102 | David | MOUSE | 2 | 25.0 | 50.0 |
| 103 | Sarah | KEYBOARD | 1 | 50.0 | 50.0 |
| 104 | James | MONITOR | 2 | 200.0 | 400.0 |
| 105 | Emma | HEADPHONES | 3 | 40.0 | 120.0 |

## Verified JSON, Parquet, and API Results

| Output | Result |
| :--- | :--- |
| `output/orders.json` | 5 orders, with IDs stored as strings, quantities as integers, and prices and totals as numbers. |
| `output/orders.parquet` | The same 5 orders with Snappy compression. PyArrow inferred `int64` for IDs and quantities, `double` for prices and totals, and `string` for customers and products. |
| `output/products.json` | 30 products from the default API page. They matched the first 30 records in the paginated output. |
| `output/products_full.json` | 194 unique products across 7 pages. The first 6 pages had 30 products each, and the last page had 14. |

The API counts are from the Dec 2, 2026 run and can change as the catalog changes.

---

<p align="center"><sub>Clean data · Clear logic · Reliable workflows</sub></p>
