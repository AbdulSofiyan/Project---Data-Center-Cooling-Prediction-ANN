
from pathlib import Path
import joblib
import pandas as pd
import matplotlib.pyplot as plt

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

TEST_PATH = PROJECT_ROOT / "data" / "processed" / "splits" / "test.csv"
ARTIFACT_DIR = PROJECT_ROOT / "ml" / "artifacts"
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# Load test dataset to obtain feature names
test_df = pd.read_csv(TEST_PATH)

X_test = test_df.drop(columns=["timestamp", "target_temp"])

# Models to analyse
models = {
    "Random Forest": "random_forest.pkl",
    "XGBoost": "xgboost.pkl"
}

all_importance = {}

for model_name, file_name in models.items():

    model_path = ARTIFACT_DIR / file_name

    if not model_path.exists():
        print(f"Model not found: {model_path}")
        continue

    model = joblib.load(model_path)

    if not hasattr(model, "feature_importances_"):
        print(f"{model_name} does not provide built-in feature importance.")
        continue

    importance_values = model.feature_importances_

    if len(importance_values) != len(X_test.columns):
        print(f"Feature count mismatch for {model_name}.")
        continue

    importance_df = pd.DataFrame({
        "Feature": X_test.columns,
        "Importance": importance_values
    })

    importance_df = importance_df.sort_values(
        by="Importance",
        ascending=False
    )

    all_importance[model_name] = importance_df

    print(f"\n{model_name} - TOP 15 FEATURES")
    print(importance_df.head(15).to_string(index=False))

    # Save individual feature importance
    output_csv = REPORT_DIR / (
        model_name.lower().replace(" ", "_") + "_feature_importance.csv"
    )

    importance_df.to_csv(output_csv, index=False)

    # Plot top 15 features
    top_features = importance_df.head(15).sort_values(
        by="Importance"
    )

    plt.figure(figsize=(10, 7))

    plt.barh(
        top_features["Feature"],
        top_features["Importance"]
    )

    plt.title(f"{model_name} - Feature Importance")
    plt.xlabel("Importance Score")
    plt.ylabel("Sensor Features")
    plt.tight_layout()

    output_image = REPORT_DIR / (
        model_name.lower().replace(" ", "_") + "_feature_importance.png"
    )

    plt.savefig(output_image, dpi=300)
    plt.close()

    print("Saved:", output_image)

# Combined comparison
if all_importance:

    combined_df = pd.concat(
        [
            df.assign(Model=model_name)
            for model_name, df in all_importance.items()
        ],
        ignore_index=True
    )

    combined_path = REPORT_DIR / "combined_feature_importance.csv"
    combined_df.to_csv(combined_path, index=False)

    print("\nCombined feature importance saved:", combined_path)

print("\nFEATURE IMPORTANCE ANALYSIS COMPLETED")
