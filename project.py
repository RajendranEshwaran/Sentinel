import csv
import sys
from pathlib import Path


def read_csv_from_floder(folder_name, file_name) -> list[dict]:
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / folder_name / file_name

    if not file_path.exists():
        raise FileNotFoundError(f"Could not find the csv file")
    
    with file_path.open(mode='r', newline= "", encoding="utf-8") as infile:
        reader = csv.DictReader(infile)
        data = list(reader)

    return data


def main():
    folder = "data"
    filename = "transactions.csv"

    try:
        records = read_csv_from_floder(folder, filename)

        # Print out the results
        print(f"Successfully loaded {len(records)} rows.\n")
        for row in records:
            print(row)
        # Print out the error 
    except FileNotFoundError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()

