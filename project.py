import csv
import sys
from pathlib import Path


def load_transactions_from_csvFile(folder_name, file_name) -> list[dict]:
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / folder_name / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"Could not find the csv file")
    
    data = []
    with file_path.open(mode='r', newline= "", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            txn_amount = row["amount"].replace("$", "").replace(",", "").strip()
            row["amount"] = float(txn_amount) if txn_amount else 0.0
            data.append(row)

    return data


def main():
    folder = "data"
    filename = "transactions.csv"

    try:
        records = load_transactions_from_csvFile(folder, filename)

        # Print out the results
        print(f"Successfully loaded {len(records)} rows.\n")
        for row in records:
            print(row["amount"], type(row["amount"]), row)
        # Print out the error 
    except FileNotFoundError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

