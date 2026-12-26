
from pathlib import Path
import pandas as pd

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

INPUT_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "cooling_sensor_data.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = OUTPUT_DIR / "cooling_features.csv"

# ==========================================
# 2. LOAD DATA
# ==========================================

df = pd.read_csv(INPUT_FILE, parse_dates=["timestamp"])

df = df.sort_values("timestamp").reset_index(drop=True)

print("Original dataset shape:", df.shape)

# ==========================================
# 3. CREATE TIME FEATURES
# ==========================================

df["hour"] = df["timestamp"].dt.hour
df["day"] = df["timestamp"].dt.day
df["month"] = df["timestamp"].dt.month
df["day_of_week"] = df["timestamp"].dt.dayofweek

# ==========================================
# 4. CREATE LAG FEATURES
# ==========================================

for lag in [1, 2, 3, 6]:

    df[f"inlet_temp_lag_{lag}"] = (
        df["inlet_temp"].shift(lag)
    )

    df[f"outlet_temp_lag_{lag}"] = (
        df["outlet_temp"].shift(lag)
    )

    df[f"power_lag_{lag}"] = (
        df["power_consumption"].shift(lag)
    )

# ==========================================
# 5. CREATE ROLLING FEATURES
# ==========================================

for window in [3, 6]:

    df[f"inlet_temp_rolling_mean_{window}"] = (
        df["inlet_temp"]
        .shift(1)
        .rolling(window)
        .mean()
    )

    df[f"outlet_temp_rolling_mean_{window}"] = (
        df["outlet_temp"]
        .shift(1)
        .rolling(window)
        .mean()
    )

    df[f"power_rolling_mean_{window}"] = (
        df["power_consumption"]
        .shift(1)
        .rolling(window)
        .mean()
    )

# ==========================================
# 6. CREATE TARGET VARIABLE
# ==========================================

# Predict inlet temperature 30 minutes ahead

df["target_temp"] = df["inlet_temp"].shift(-3)

# ==========================================
# 7. REMOVE ROWS WITH GENERATED NaN VALUES
# ==========================================

df = df.dropna().reset_index(drop=True)

# ==========================================
# 8. SAVE DATASET
# ==========================================

df.to_csv(OUTPUT_FILE, index=False)

# ==========================================
# 9. DISPLAY RESULTS
# ==========================================

print("\n========== FEATURE ENGINEERING RESULTS ==========")

print("Final shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

print("\nFirst five records:")
print(df.head())

print("\nSaved successfully:")
print(OUTPUT_FILE)
