import csv
from pathlib import Path
import random


def load_data(file_path):
    houses = []
    with open(file_path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            houses.append(
                {
                    "id": int(row["id"]),
                    "price": float(row["price"]),
                    "bedrooms": int(float(row["bedrooms"])),
                    "bathrooms": float(row["bathrooms"]),
                    "sqft_living": int(float(row["sqft_living"])),
                    "floors": float(row["floors"]),
                    "condition": row["condition"],
                    "grade": int(float(row["grade"])),
                    "yr_built": int(float(row["yr_built"])),
                    "zipcode": row["zipcode"],
                }
            )
    return houses


def sample_data(houses, n, seed=42):
    if n >= len(houses):
        return list(houses)
    rand = random.Random(seed)
    return rand.sample(houses, n)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    data = load_data(root / "data" / "house_prices.csv")
    print("Total data:", len(data))
    print("Sample row 0:", data[0])
