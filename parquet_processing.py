import pyarrow.csv as csv
import pyarrow.parquet as pq

# Read the cleaned CSV dataset
table = csv.read_csv("output/cleaned_orders.csv")

# Convert CSV data into compressed Parquet format
pq.write_table(table, "output/orders.parquet", compression="snappy")

# Read the Parquet file
data = pq.read_table("output/orders.parquet")

# Display records and column data types
print(data.to_pylist())
print(data.schema)