
from pathlib import Path

import pandas as pd
import numpy as np
import joblib

from xgboost import XGBRegressor

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[2]

SPLIT_DIR = PROJECT_ROOT / "data" / "processed" / "splits"
ARTIFACT_DIR = PROJECT_ROOT / "ml" / "artifacts"
PREDICTION_DIR = PROJECT_ROOT / "data" / "predictions"

ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)
PREDICTION_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
train_df = pd.read_csv(SPLIT_DIR / "train.csv")
test_df = pd.read_csv(SPLIT_DIR / "test.csv")

target = "target_temp"

feature_columns = [
    col for col in train_df.columns
    if col not in ["timestamp", target]
]

X_train = train_df[feature_columns]
y_train = train_df[target]

X_test = test_df[feature_columns]
y_test = test_df[target]

print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)

# Create XGBoost model
model = XGBRegressor(
    n_estimators=300,
    learning_rate=0.05,
    max_depth=5,
    subsample=0.8,
    colsample_bytree=0.8,
    objective="reg:squarederror",
    random_state=42,
    n_jobs=-1
)

# Train model
print("\nTraining XGBoost model...")

model.fit(X_train, y_train)

print("Training completed.")

# Predictions
y_pred = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\n========== XGBOOST RESULTS ==========")

print(f"MAE  : {mae:.4f}")
print(f"MSE  : {mse:.4f}")
print(f"RMSE : {rmse:.4f}")
print(f"R2   : {r2:.4f}")

# Save model
model_path = ARTIFACT_DIR / "xgboost.pkl"

joblib.dump(model, model_path)

print("\nModel saved:", model_path)

# Save predictions
results = pd.DataFrame({
    "timestamp": test_df["timestamp"],
    "actual_temp": y_test,
    "predicted_temp": y_pred
})

prediction_path = PREDICTION_DIR / "xgboost_predictions.csv"

results.to_csv(prediction_path, index=False)

print("Predictions saved:", prediction_path)

print("\nFirst 10 predictions:")
print(results.head(10))

print("\nXGBOOST COMPLETED SUCCESSFULLY")
