
from pathlib import Path
import pandas as pd

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. DATASET FILES
# ==========================================

INLET_FILE = RAW_DIR / "Marconi_A2_Inlet_Air_Temp.csv.gz"

OUTLET_FILE = RAW_DIR / "Marconi_A2_Outlet_Air_Temp.csv.gz"

POWER_FILE = RAW_DIR / "Marconi_A2_Power_Consumption.csv.gz"

# Select one common sensor
SENSOR_ID = "r065c01s01"

# ==========================================
# 3. LOAD SELECTED SENSOR DATA
# ==========================================

def load_sensor_data(file_path, column_name):

    print(f"\nLoading: {file_path.name}")

    df = pd.read_csv(
        file_path,
        usecols=["index", SENSOR_ID]
    )

    # Rename columns
    df.columns = ["timestamp", column_name]

    # Convert timestamp
    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )

    # Convert measurements to numeric
    df[column_name] = pd.to_numeric(
        df[column_name],
        errors="coerce"
    )

    # Remove invalid timestamps
    df = df.dropna(subset=["timestamp"])

    # Sort by timestamp
    df = df.sort_values("timestamp")

    # Check duplicate timestamps
    if df["timestamp"].duplicated().any():
        raise ValueError(
            f"Duplicate timestamps found in {file_path.name}"
        )

    print("Shape:", df.shape)
    print("Missing values:", df[column_name].isna().sum())

    return df


# ==========================================
# 4. LOAD ALL THREE DATASETS
# ==========================================

inlet = load_sensor_data(
    INLET_FILE,
    "inlet_temp"
)

outlet = load_sensor_data(
    OUTLET_FILE,
    "outlet_temp"
)

power = load_sensor_data(
    POWER_FILE,
    "power_consumption"
)

# ==========================================
# 5. MERGE USING TIMESTAMP
# ==========================================

print("\nMerging datasets...")

merged = inlet.merge(
    outlet,
    on="timestamp",
    how="inner",
    validate="one_to_one"
)

merged = merged.merge(
    power,
    on="timestamp",
    how="inner",
    validate="one_to_one"
)

# ==========================================
# 6. CLEAN FINAL DATA
# ==========================================

merged = merged.sort_values("timestamp")

# Remove rows with missing measurements
merged = merged.dropna()

# Reset index
merged = merged.reset_index(drop=True)

# ==========================================
# 7. DATASET INFORMATION
# ==========================================

print("\n========== MERGED DATASET ==========")

print("Shape:", merged.shape)

print("\nColumns:")
print(merged.columns.tolist())

print("\nMissing values:")
print(merged.isnull().sum())

print("\nFirst five records:")
print(merged.head())

print("\nTimestamp interval:")
print(merged["timestamp"].diff().value_counts().head())

# ==========================================
# 8. SAVE PROCESSED DATA
# ==========================================

output_file = PROCESSED_DIR / "cooling_sensor_data.csv"

merged.to_csv(output_file, index=False)

print("\n====================================")
print("DATA MERGING COMPLETED SUCCESSFULLY")
print("Saved location:")
print(output_file)
print("====================================")
