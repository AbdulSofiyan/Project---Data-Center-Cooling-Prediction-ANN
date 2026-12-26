
from pathlib import Path

import pandas as pd
import numpy as np
import joblib
import tensorflow as tf

from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping

# Reproducibility
np.random.seed(42)
tf.random.set_seed(42)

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

# Scale features
scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Build ANN architecture
model = Sequential([
    Input(shape=(X_train_scaled.shape[1],)),

    Dense(128, activation="relu"),
    Dropout(0.2),

    Dense(64, activation="relu"),
    Dropout(0.2),

    Dense(32, activation="relu"),

    Dense(1, activation="linear")
])

# Compile model
model.compile(
    optimizer="adam",
    loss="mse",
    metrics=["mae"]
)

print("\n========== ANN ARCHITECTURE ==========")
model.summary()

# Early stopping
early_stopping = EarlyStopping(
    monitor="val_loss",
    patience=10,
    restore_best_weights=True
)

# Train model
print("\nTraining ANN model...")

history = model.fit(
    X_train_scaled,
    y_train,
    validation_split=0.2,
    epochs=100,
    batch_size=64,
    callbacks=[early_stopping],
    verbose=1,
    shuffle=False
)

print("\nANN training completed.")

# Predictions
y_pred = model.predict(X_test_scaled).flatten()

# Evaluation
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
r2 = r2_score(y_test, y_pred)

print("\n========== ANN RESULTS ==========")

print(f"MAE  : {mae:.4f}")
print(f"MSE  : {mse:.4f}")
print(f"RMSE : {rmse:.4f}")
print(f"R2   : {r2:.4f}")

# Save ANN model
model_path = ARTIFACT_DIR / "ann_model.keras"
model.save(model_path)

print("\nANN model saved:", model_path)

# Save scaler
scaler_path = ARTIFACT_DIR / "ann_scaler.pkl"
joblib.dump(scaler, scaler_path)

print("Scaler saved:", scaler_path)

# Save predictions
results = pd.DataFrame({
    "timestamp": test_df["timestamp"],
    "actual_temp": y_test,
    "predicted_temp": y_pred
})

prediction_path = PREDICTION_DIR / "ann_predictions.csv"
results.to_csv(prediction_path, index=False)

print("Predictions saved:", prediction_path)

print("\nFirst 10 predictions:")
print(results.head(10))

print("\nANN COMPLETED SUCCESSFULLY")
