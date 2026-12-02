import csv

with open("datasets/orders.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)
