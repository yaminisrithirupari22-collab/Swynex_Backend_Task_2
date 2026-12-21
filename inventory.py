import csv
import json
import os

INPUT_FILE = "input/practice-data (1).csv"
OUTPUT_FILE = "output/inventory.json"


def load_stock():
    if not os.path.exists(INPUT_FILE):
        return []

    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames:
            return []

        return list(reader)

def save_stock(records):
    os.makedirs("output", exist_ok=True)

    with open(OUTPUT_FILE, "w") as file:
        json.dump(records, file, indent=4)


def create_stock(records, new_record):
    if int(new_record["quantity"]) < 0:
        raise ValueError("Negative stock is not allowed")

    if any(r["sku"] == new_record["sku"] for r in records):
        raise ValueError("SKU already exists")

    records.append(new_record)
    save_stock(records)


def read_stock(records):
    return records


def update_stock(records, sku, new_quantity):
    if new_quantity < 0:
        raise ValueError("Negative stock is not allowed")

    for record in records:
        if record["sku"] == sku:
            record["quantity"] = str(new_quantity)
            save_stock(records)
            return True

    return False


def delete_stock(records, sku):
    for record in records:
        if record["sku"] == sku:
            records.remove(record)
            save_stock(records)
            return True

    return False


if __name__ == "__main__":
    stock_records = load_stock()
    save_stock(stock_records)

    print("Inventory loaded successfully!")
    print("Total stock records:", len(stock_records))