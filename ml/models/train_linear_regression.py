
from pathlib import Path

import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

import numpy as np

# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SPLIT_DIR = PROJECT_ROOT / "data" / "processed" / "splits"

ARTIFACT_DIR = PROJECT_ROOT / "ml" / "artifacts"
ARTIFACT_DIR.mkdir(parents=True, exist_ok=True)

PREDICTION_DIR = PROJECT_ROOT / "data" / "predictions"
PREDICTION_DIR.mkdir(parents=True, exist_ok=True)

# ==========================================
# 2. LOAD TRAIN AND TEST DATA
# ==========================================

train_df = pd.read_csv(SPLIT_DIR / "train.csv")
test_df = pd.read_csv(SPLIT_DIR / "test.csv")

target = "target_temp"

excluded_columns = ["timestamp", target]

feature_columns = [
    col for col in train_df.columns
    if col not in excluded_columns
]

X_train = train_df[feature_columns]
y_train = train_df[target]

X_test = test_df[feature_columns]
y_test = test_df[target]

print("Training shape:", X_train.shape)
print("Testing shape:", X_test.shape)

# ==========================================
# 3. BUILD MODEL PIPELINE
# ==========================================

model = Pipeline([
    ("scaler", StandardScaler()),
    ("regressor", LinearRegression())
])

# ==========================================
# 4. TRAIN MODEL
# ==========================================

print("\nTraining Linear Regression model...")

model.fit(X_train, y_train)

print("Training completed.")

# ==========================================
# 5. MAKE PREDICTIONS
# ==========================================

y_pred = model.predict(X_test)

# ==========================================
# 6. EVALUATE MODEL
# ==========================================

mae = mean_absolute_error(y_test, y_pred)

mse = mean_squared_error(y_test, y_pred)

rmse = np.sqrt(mse)

r2 = r2_score(y_test, y_pred)

print("\n========== LINEAR REGRESSION RESULTS ==========")

print(f"MAE  : {mae:.4f}")
print(f"MSE  : {mse:.4f}")
print(f"RMSE : {rmse:.4f}")
print(f"R2   : {r2:.4f}")

# ==========================================
# 7. SAVE MODEL
# ==========================================

model_path = ARTIFACT_DIR / "linear_regression.pkl"

joblib.dump(model, model_path)

print("\nModel saved:", model_path)

# ==========================================
# 8. SAVE PREDICTIONS
# ==========================================

results = pd.DataFrame({
    "timestamp": test_df["timestamp"],
    "actual_temp": y_test,
    "predicted_temp": y_pred
})

prediction_path = (
    PREDICTION_DIR / "linear_regression_predictions.csv"
)

results.to_csv(prediction_path, index=False)

print("Predictions saved:", prediction_path)

print("\nFirst 10 predictions:")
print(results.head(10))

print("\nLINEAR REGRESSION COMPLETED SUCCESSFULLY")
