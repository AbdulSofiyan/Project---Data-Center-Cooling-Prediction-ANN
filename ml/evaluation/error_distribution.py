
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parents[2]

PREDICTION_DIR = PROJECT_ROOT / "data" / "predictions"
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

prediction_files = {
    "Linear Regression": "linear_regression_predictions.csv",
    "Random Forest": "random_forest_predictions.csv",
    "XGBoost": "xgboost_predictions.csv",
    "ANN": "ann_predictions.csv"
}

plt.figure(figsize=(12, 6))

for model_name, file_name in prediction_files.items():

    file_path = PREDICTION_DIR / file_name

    if not file_path.exists():
        print(f"File not found: {file_name}")
        continue

    df = pd.read_csv(file_path)

    required_columns = ["actual_temp", "predicted_temp"]

    if not all(col in df.columns for col in required_columns):
        print(f"Required columns missing in {file_name}")
        continue

    # Calculate prediction errors
    errors = df["actual_temp"] - df["predicted_temp"]

    # Plot error distribution
    plt.hist(
        errors.dropna(),
        bins=50,
        alpha=0.4,
        label=model_name
    )

    print(f"\n{model_name}")
    print("Mean Error:", errors.mean())
    print("Standard Deviation:", errors.std())
    print("Maximum Absolute Error:", errors.abs().max())

plt.axvline(0, linestyle="--", linewidth=2, label="Zero Error")

plt.title("Prediction Error Distribution - All Models")
plt.xlabel("Prediction Error (Actual - Predicted)")
plt.ylabel("Frequency")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

output_path = REPORT_DIR / "prediction_error_distribution.png"

plt.savefig(output_path, dpi=300)
plt.show()

print("\nERROR DISTRIBUTION ANALYSIS COMPLETED")
print("Chart saved at:", output_path)
