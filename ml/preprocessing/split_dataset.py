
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
    / "cooling_features.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "data" / "processed" / "splits"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(INPUT_FILE, parse_dates=["timestamp"])

df = df.sort_values("timestamp").reset_index(drop=True)

print("Original dataset shape:", df.shape)

# ==========================================
# 3. CHRONOLOGICAL SPLIT
# ==========================================

split_index = int(len(df) * 0.80)

# Training targets must not extend into test period.
prediction_horizon = 3

train_df = df.iloc[:split_index - prediction_horizon].copy()
test_df = df.iloc[split_index:].copy()

# ==========================================
# 4. DEFINE FEATURES AND TARGET
# ==========================================

target_column = "target_temp"

feature_columns = [
    column for column in df.columns
    if column not in ["timestamp", target_column]
]

X_train = train_df[feature_columns]
y_train = train_df[target_column]

X_test = test_df[feature_columns]
y_test = test_df[target_column]

# ==========================================
# 5. SAVE TRAIN AND TEST DATA
# ==========================================

train_df.to_csv(OUTPUT_DIR / "train.csv", index=False)
test_df.to_csv(OUTPUT_DIR / "test.csv", index=False)

# ==========================================
# 6. DISPLAY RESULTS
# ==========================================

print("\n========== DATA SPLITTING RESULTS ==========")

print("\nTraining features:", X_train.shape)
print("Training target:", y_train.shape)

print("\nTesting features:", X_test.shape)
print("Testing target:", y_test.shape)

print("\nTraining date range:")
print(train_df["timestamp"].min(), "to", train_df["timestamp"].max())

print("\nTesting date range:")
print(test_df["timestamp"].min(), "to", test_df["timestamp"].max())

print("\nTraining target missing values:", y_train.isna().sum())
print("Testing target missing values:", y_test.isna().sum())

print("\nFeature columns:")
print(feature_columns)

print("\nSaved files:")
print(OUTPUT_DIR / "train.csv")
print(OUTPUT_DIR / "test.csv")

print("\nTIME-SERIES SPLITTING COMPLETED SUCCESSFULLY")

