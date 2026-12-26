
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

PREDICTION_DIR = PROJECT_ROOT / "data" / "predictions"
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Prediction files
prediction_files = {
    "Linear Regression": "linear_regression_predictions.csv",
    "Random Forest": "random_forest_predictions.csv",
    "XGBoost": "xgboost_predictions.csv",
    "ANN": "ann_predictions.csv"
}

# Plot actual vs predicted for each model
for model_name, file_name in prediction_files.items():

    file_path = PREDICTION_DIR / file_name

    if not file_path.exists():
        print(f"Missing prediction file: {file_name}")
        continue

    df = pd.read_csv(file_path)

    required_columns = ["actual_temp", "predicted_temp"]

    if not all(col in df.columns for col in required_columns):
        print(f"Invalid columns in {file_name}")
        continue

    plt.figure(figsize=(10, 5))

    # Plot actual temperature
    plt.plot(
        df["actual_temp"].values[:300],
        label="Actual Temperature",
        linewidth=2
    )

    # Plot predicted temperature
    plt.plot(
        df["predicted_temp"].values[:300],
        label="Predicted Temperature",
        linewidth=1.5,
        alpha=0.8
    )

    plt.title(f"{model_name}: Actual vs Predicted Temperature")
    plt.xlabel("Sample Index")
    plt.ylabel("Temperature")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    output_path = REPORT_DIR / f"{model_name.lower().replace(' ', '_')}_actual_vs_predicted.png"

    plt.savefig(output_path, dpi=300)
    plt.show()

    print(f"Saved: {output_path}")

print("\nACTUAL VS PREDICTED ANALYSIS COMPLETED")
