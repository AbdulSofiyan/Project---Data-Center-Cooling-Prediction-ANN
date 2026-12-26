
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

summary = []

for model_name, file_name in prediction_files.items():

    file_path = PREDICTION_DIR / file_name

    if not file_path.exists():
        print(f"Missing file: {file_name}")
        continue

    df = pd.read_csv(file_path)

    required = ["actual_temp", "predicted_temp"]

    if not all(col in df.columns for col in required):
        print(f"Required columns missing: {file_name}")
        continue

    df = df.dropna(subset=required).copy()

    residuals = df["actual_temp"] - df["predicted_temp"]

    summary.append({
        "Model": model_name,
        "Mean Residual": residuals.mean(),
        "Residual Std": residuals.std(),
        "Minimum Residual": residuals.min(),
        "Maximum Residual": residuals.max()
    })

    # Residuals vs predicted temperature
    plt.figure(figsize=(9, 5))

    plt.scatter(
        df["predicted_temp"],
        residuals,
        alpha=0.35,
        s=12
    )

    plt.axhline(0, linestyle="--", linewidth=2)

    plt.title(f"{model_name} - Residuals vs Predicted")
    plt.xlabel("Predicted Temperature")
    plt.ylabel("Residual")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    output_path = REPORT_DIR / (
        model_name.lower().replace(" ", "_") + "_residuals.png"
    )

    plt.savefig(output_path, dpi=300)
    plt.close()

    print(f"Saved: {output_path}")

    # Residuals vs sample index
    plt.figure(figsize=(9, 5))

    plt.scatter(
        range(len(residuals)),
        residuals,
        alpha=0.35,
        s=12
    )

    plt.axhline(0, linestyle="--", linewidth=2)

    plt.title(f"{model_name} - Residuals vs Sample Index")
    plt.xlabel("Sample Index")
    plt.ylabel("Residual")
    plt.grid(alpha=0.3)
    plt.tight_layout()

    index_path = REPORT_DIR / (
        model_name.lower().replace(" ", "_") + "_residuals_index.png"
    )

    plt.savefig(index_path, dpi=300)
    plt.close()

    print(f"Saved: {index_path}")

# Save summary
if summary:
    summary_df = pd.DataFrame(summary)

    summary_path = REPORT_DIR / "residual_summary.csv"
    summary_df.to_csv(summary_path, index=False)

    print("\nRESIDUAL SUMMARY")
    print(summary_df.to_string(index=False))
    print("\nSummary saved:", summary_path)

print("\nRESIDUAL ANALYSIS COMPLETED")
