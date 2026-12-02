<div align="center">

# Python Data Engineering

<p><strong>CSV INGESTION · DATA CLEANING · TRANSFORMATION · ETL</strong></p>

<img src="https://img.shields.io/badge/Python-1E293B?style=for-the-badge&logo=python&logoColor=60A5FA" alt="Python" />
<img src="https://img.shields.io/badge/CSV-1E293B?style=for-the-badge&logo=files&logoColor=60A5FA" alt="CSV" />
<img src="https://img.shields.io/badge/ETL-1E293B?style=for-the-badge&logo=apacheairflow&logoColor=60A5FA" alt="ETL" />

</div>

---

## Overview

A focused set of Python standard-library scripts (`csv`, `logging`, `os`) demonstrating structured CSV ingestion, record validation, deduplication, field standardization, and end-to-end ETL output generation.

## Repository Structure

```text
python-data-engineering/
├── .gitignore
├── README.md
├── csv_reading.py
├── data_cleaning.py
├── data_transformations.py
├── etl_pipeline.py
├── datasets/
│   └── orders.csv
└── output/
    └── cleaned_orders.csv
```

## Scripts

| Script | Purpose |
| :--- | :--- |
| `csv_reading.py` | Reads `datasets/orders.csv` using `csv.DictReader` and prints all 8 raw records. |
| `data_cleaning.py` | Validates numeric types (`quantity`, `price`), filters non-positive values, deduplicates by `order_id`, and reports valid record count. |
| `data_transformations.py` | Converts numeric types, filters non-positive values, normalizes `customer` (title case) and `product` (uppercase), and computes `total_amount`. |
| `etl_pipeline.py` | Runs extract, validate, deduplicate, transform, and load steps with `logging`, writing the cleaned dataset to `output/cleaned_orders.csv`. |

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

---

<p align="center"><sub>Clean data · Clear logic · Reliable workflows</sub></p>
