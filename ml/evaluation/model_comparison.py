
from pathlib import Path

import numpy as np
import pandas as pd
import joblib

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# ==================================================
# 1. PROJECT PATHS
# ==================================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SPLIT_DIR = PROJECT_ROOT / "data" / "processed" / "splits"
ARTIFACT_DIR = PROJECT_ROOT / "ml" / "artifacts"
PREDICTION_DIR = PROJECT_ROOT / "data" / "predictions"
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

print("\n" + "=" * 60)
print("       MODEL COMPARISON STARTED")
print("=" * 60)


# ==================================================
# 2. LOAD TEST DATASET
# ==================================================

print("\nLoading test dataset...")

test_df = pd.read_csv(SPLIT_DIR / "test.csv")

target = "target_temp"

feature_columns = [
    col for col in test_df.columns
    if col not in ["timestamp", target]
]

X_test = test_df[feature_columns]
y_test = test_df[target]

print("Test dataset loaded successfully.")

print("Test samples:", len(X_test))
print("Features:", len(feature_columns))


# ==================================================
# 3. INITIALIZE RESULTS
# ==================================================

results = []

all_predictions = pd.DataFrame({
    "timestamp": test_df["timestamp"],
    "actual_temp": y_test
})


# ==================================================
# 4. EVALUATION FUNCTION
# ==================================================

def evaluate_model(model_name, y_true, y_pred):

    y_pred = np.asarray(y_pred).flatten()
    y_true = np.asarray(y_true).flatten()

    if len(y_true) != len(y_pred):
        raise ValueError(
            f"Prediction length mismatch for {model_name}"
        )

    if not np.isfinite(y_pred).all():
        raise ValueError(
            f"Non-finite predictions found in {model_name}"
        )

    mae = mean_absolute_error(y_true, y_pred)

    mse = mean_squared_error(y_true, y_pred)

    rmse = np.sqrt(mse)

    r2 = r2_score(y_true, y_pred)

    results.append({
        "Model": model_name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2 Score": r2
    })

    all_predictions[model_name] = y_pred

    print("\n" + "-" * 45)
    print(f"MODEL: {model_name}")
    print("-" * 45)

    print(f"MAE  : {mae:.4f}")
    print(f"MSE  : {mse:.4f}")
    print(f"RMSE : {rmse:.4f}")
    print(f"R2   : {r2:.4f}")


# ==================================================
# 5. LINEAR REGRESSION EVALUATION
# ==================================================

print("\nEvaluating Linear Regression...")

linear_model = joblib.load(
    ARTIFACT_DIR / "linear_regression.pkl"
)

linear_predictions = linear_model.predict(X_test)

evaluate_model(
    "Linear Regression",
    y_test,
    linear_predictions
)


# ==================================================
# 6. RANDOM FOREST EVALUATION
# ==================================================

print("\nEvaluating Random Forest...")

rf_model = joblib.load(
    ARTIFACT_DIR / "random_forest.pkl"
)

rf_predictions = rf_model.predict(X_test)

evaluate_model(
    "Random Forest",
    y_test,
    rf_predictions
)


# ==================================================
# 7. XGBOOST EVALUATION
# ==================================================

print("\nEvaluating XGBoost...")

xgb_model = joblib.load(
    ARTIFACT_DIR / "xgboost.pkl"
)

xgb_predictions = xgb_model.predict(X_test)

evaluate_model(
    "XGBoost",
    y_test,
    xgb_predictions
)


# ==================================================
# 8. ANN EVALUATION USING SAVED PREDICTIONS
# ==================================================

print("\nEvaluating ANN using saved predictions...")

ann_prediction_path = (
    PREDICTION_DIR / "ann_predictions.csv"
)

ann_df = pd.read_csv(ann_prediction_path)

# Validate timestamps
ann_timestamps = pd.to_datetime(
    ann_df["timestamp"]
).reset_index(drop=True)

test_timestamps = pd.to_datetime(
    test_df["timestamp"]
).reset_index(drop=True)

if not ann_timestamps.equals(test_timestamps):

    raise ValueError(
        "ANN timestamps do not match test dataset."
    )

# Validate actual target values
if not np.allclose(
    ann_df["actual_temp"].to_numpy(),
    y_test.to_numpy()
):

    raise ValueError(
        "ANN actual values do not match test target values."
    )

ann_predictions = ann_df["predicted_temp"].to_numpy()

evaluate_model(
    "ANN",
    y_test,
    ann_predictions
)


# ==================================================
# 9. CREATE MODEL COMPARISON TABLE
# ==================================================

print("\nCreating model comparison table...")

comparison_df = pd.DataFrame(results)

comparison_df = comparison_df.sort_values(
    by="RMSE",
    ascending=True
).reset_index(drop=True)

comparison_df.insert(
    0,
    "Rank",
    range(1, len(comparison_df) + 1)
)


# ==================================================
# 10. DISPLAY FINAL RESULTS
# ==================================================

print("\n" + "=" * 60)
print("             FINAL MODEL COMPARISON")
print("=" * 60)

print(
    comparison_df.to_string(
        index=False,
        float_format=lambda x: f"{x:.4f}"
    )
)


# ==================================================
# 11. IDENTIFY BEST MODEL
# ==================================================

best_model = comparison_df.iloc[0]

print("\n" + "=" * 60)
print("             BEST PERFORMING MODEL")
print("=" * 60)

print("Model Name :", best_model["Model"])
print(f"MAE        : {best_model['MAE']:.4f}")
print(f"MSE        : {best_model['MSE']:.4f}")
print(f"RMSE       : {best_model['RMSE']:.4f}")
print(f"R2 Score   : {best_model['R2 Score']:.4f}")


# ==================================================
# 12. SAVE COMPARISON REPORT
# ==================================================

comparison_path = (
    REPORT_DIR / "model_comparison.csv"
)

comparison_df.to_csv(
    comparison_path,
    index=False
)

print("\nComparison report saved:")
print(comparison_path)


# ==================================================
# 13. SAVE ALL MODEL PREDICTIONS
# ==================================================

prediction_path = (
    PREDICTION_DIR / "model_comparison_predictions.csv"
)

all_predictions.to_csv(
    prediction_path,
    index=False
)

print("\nAll model predictions saved:")
print(prediction_path)


# ==================================================
# 14. FINAL STATUS
# ==================================================

print("\n" + "=" * 60)
print("       MODEL COMPARISON COMPLETED")
print("=" * 60)

print("\nTotal models evaluated:", len(results))
print("Best model:", best_model["Model"])

print("\nProject 9 evaluation completed successfully!")
