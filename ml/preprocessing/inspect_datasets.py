
from pathlib import Path
import pandas as pd

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Raw dataset directory
RAW_DIR = PROJECT_ROOT / "data" / "raw"

# Find CSV and compressed CSV files
dataset_files = sorted(
    list(RAW_DIR.glob("*.csv")) +
    list(RAW_DIR.glob("*.csv.gz"))
)

print("=" * 60)
print("DATA CENTER COOLING PREDICTOR")
print("DATASET INSPECTION")
print("=" * 60)

if len(dataset_files) == 0:
    raise FileNotFoundError(
        f"No CSV files found in: {RAW_DIR}\n"
        "Please place your three datasets inside data/raw."
    )

print(f"\nDatasets found: {len(dataset_files)}")

for file in dataset_files:

    print("\n" + "=" * 60)
    print("FILE:", file.name)
    print("=" * 60)

    try:
        df = pd.read_csv(file)

        print("\nShape:", df.shape)

        print("\nColumns:")
        print(df.columns.tolist())

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        print(df.isnull().sum())

        print("\nDuplicate rows:", df.duplicated().sum())

        print("\nFirst five records:")
        print(df.head())

    except Exception as error:
        print(f"Error reading {file.name}: {error}")

print("\nDataset inspection completed.")
