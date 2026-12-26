
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load model comparison
comparison_path = REPORT_DIR / "model_comparison.csv"

if not comparison_path.exists():
    raise FileNotFoundError(
        "model_comparison.csv not found. Run model_comparison.py first."
    )

comparison = pd.read_csv(comparison_path)

# Load residual summary
residual_path = REPORT_DIR / "residual_summary.csv"

if residual_path.exists():
    residuals = pd.read_csv(residual_path)
else:
    residuals = pd.DataFrame()
    print("Warning: residual_summary.csv not found.")

# Load feature importance
feature_path = REPORT_DIR / "combined_feature_importance.csv"

if feature_path.exists():
    features = pd.read_csv(feature_path)
else:
    features = pd.DataFrame()
    print("Warning: combined_feature_importance.csv not found.")

# Display model performance
print("\n========== MODEL PERFORMANCE ==========")
print(comparison.to_string(index=False))

# Identify best model using lowest RMSE
best_model = comparison.sort_values("RMSE").iloc[0]

print("\n========== BEST MODEL ==========")
print("Model:", best_model["Model"])
print("MAE:", best_model["MAE"])
print("MSE:", best_model["MSE"])
print("RMSE:", best_model["RMSE"])
print("R2 Score:", best_model["R2 Score"])

# Display residual analysis
if not residuals.empty:
    print("\n========== RESIDUAL ANALYSIS ==========")
    print(residuals.to_string(index=False))

# Display top features
if not features.empty:
    print("\n========== TOP FEATURES ==========")

    for model_name in features["Model"].unique():
        print(f"\n{model_name}")

        top = (
            features[features["Model"] == model_name]
            .sort_values("Importance", ascending=False)
            .head(5)
        )

        print(top[["Feature", "Importance"]].to_string(index=False))

# Save a text report
output_path = REPORT_DIR / "final_evaluation_summary.txt"

with open(output_path, "w", encoding="utf-8") as file:

    file.write("DATA CENTER COOLING - FINAL EVALUATION SUMMARY\n")
    file.write("=" * 55 + "\n\n")

    file.write("MODEL PERFORMANCE\n")
    file.write(comparison.to_string(index=False))
    file.write("\n\n")

    file.write("BEST MODEL BASED ON LOWEST RMSE\n")
    file.write(best_model.to_string())
    file.write("\n\n")

    if not residuals.empty:
        file.write("RESIDUAL ANALYSIS\n")
        file.write(residuals.to_string(index=False))
        file.write("\n\n")

    if not features.empty:
        file.write("FEATURE IMPORTANCE\n")

        for model_name in features["Model"].unique():
            file.write(f"\n{model_name}\n")

            top = (
                features[features["Model"] == model_name]
                .sort_values("Importance", ascending=False)
                .head(5)
            )

            file.write(top.to_string(index=False))
            file.write("\n")

print("\nFINAL EVALUATION SUMMARY GENERATED")
print("Saved at:", output_path)
