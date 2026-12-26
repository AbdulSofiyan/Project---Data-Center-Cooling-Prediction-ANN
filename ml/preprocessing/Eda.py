from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ------------------------------------------------
# 1. Project paths
# ------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_FILE = PROJECT_ROOT / "data" / "processed" / "cooling_sensor_data.csv"

FIGURE_DIR = PROJECT_ROOT / "reports" / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------
# 2. Load dataset
# ------------------------------------------------

df = pd.read_csv(DATA_FILE, parse_dates=["timestamp"])

print("\n========== DATASET INFORMATION ==========")

print("\nShape:")
print(df.shape)

print("\nFirst five records:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nStatistical summary:")
print(df.describe())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

print("\nTimestamp range:")
print("Start:", df["timestamp"].min())
print("End:", df["timestamp"].max())

print("\nTimestamp intervals:")
print(df["timestamp"].diff().value_counts().head())

# ------------------------------------------------
# 3. Temperature distributions
# ------------------------------------------------

plt.figure(figsize=(10, 5))

sns.histplot(df["inlet_temp"], kde=True, label="Inlet Temperature")
sns.histplot(df["outlet_temp"], kde=True, label="Outlet Temperature")

plt.title("Temperature Distribution")
plt.xlabel("Temperature")
plt.ylabel("Frequency")
plt.legend()
plt.tight_layout()

plt.savefig(FIGURE_DIR / "temperature_distribution.png")
plt.close()

# ------------------------------------------------
# 4. Inlet and outlet temperature trends
# ------------------------------------------------

plt.figure(figsize=(14, 5))

plt.plot(df["timestamp"], df["inlet_temp"], label="Inlet Temperature")
plt.plot(df["timestamp"], df["outlet_temp"], label="Outlet Temperature")

plt.title("Inlet vs Outlet Temperature Over Time")
plt.xlabel("Timestamp")
plt.ylabel("Temperature")
plt.legend()
plt.tight_layout()

plt.savefig(FIGURE_DIR / "temperature_trends.png")
plt.close()

# ------------------------------------------------
# 5. Power consumption trend
# ------------------------------------------------

plt.figure(figsize=(14, 5))

plt.plot(
    df["timestamp"],
    df["power_consumption"],
    label="Power Consumption"
)

plt.title("Power Consumption Over Time")
plt.xlabel("Timestamp")
plt.ylabel("Power Consumption")
plt.legend()
plt.tight_layout()

plt.savefig(FIGURE_DIR / "power_consumption_trend.png")
plt.close()
# ------------------------------------------------
# 6. Correlation heatmap
# ------------------------------------------------

numeric_df = df.select_dtypes(include="number")

plt.figure(figsize=(8, 6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Feature Correlation Heatmap")
plt.tight_layout()

plt.savefig(FIGURE_DIR / "correlation_heatmap.png")
plt.close()
# ------------------------------------------------
# 7. Boxplots for outlier inspection
# ------------------------------------------------

for column in numeric_df.columns:

    plt.figure(figsize=(8, 4))

    sns.boxplot(x=df[column])

    plt.title(f"Outlier Inspection: {column}")
    plt.xlabel(column)
    plt.tight_layout()

    plt.savefig(FIGURE_DIR / f"{column}_boxplot.png")
    plt.close()

print("\nEDA COMPLETED SUCCESSFULLY")
print("Graphs saved in:", FIGURE_DIR)


print("\nGenerating EDA graphs...")

# Check numerical correlations
print("\n========== CORRELATION MATRIX ==========")
print(df[[
    "inlet_temp",
    "outlet_temp",
    "power_consumption"
]].corr())

# Check extreme values
print("\n========== OUTLIER SUMMARY ==========")

for column in ["inlet_temp", "outlet_temp", "power_consumption"]:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower) |
        (df[column] > upper)
    ]

    print(f"{column}: {len(outliers)} potential outliers")

print("\nEDA analysis completed.")
