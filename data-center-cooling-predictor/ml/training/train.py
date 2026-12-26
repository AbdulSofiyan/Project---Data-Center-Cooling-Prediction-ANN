import joblib
import numpy as np
from pathlib import Path
from sklearn.preprocessing import StandardScaler

from ml.models.ann_model import build_ann
from ml.training.callbacks import get_callbacks

def train_model(X_train, y_train, X_val, y_val, artifacts_dir: Path):
    artifacts_dir.mkdir(parents=True, exist_ok=True)

    # Scale
    scaler_X = StandardScaler()
    scaler_y = StandardScaler()

    X_train_scaled = scaler_X.fit_transform(X_train)
    X_val_scaled = scaler_X.transform(X_val)

    y_train_scaled = scaler_y.fit_transform(y_train.reshape(-1, 1))
    y_val_scaled = scaler_y.transform(y_val.reshape(-1, 1))

    # Build model
    model = build_ann(input_dim=X_train_scaled.shape[1])

    # Callbacks
    callbacks = get_callbacks(artifacts_dir)

    # Train
    history = model.fit(
        X_train_scaled,
        y_train_scaled,
        validation_data=(X_val_scaled, y_val_scaled),
        epochs=100,
        batch_size=64,
        callbacks=callbacks,
        verbose=1
    )

    # Save final model + scalers
    model.save(artifacts_dir / "cooling_ann.keras")
    joblib.dump(scaler_X, artifacts_dir / "scaler_X.pkl")
    joblib.dump(scaler_y, artifacts_dir / "scaler_y.pkl")

    print("Model and scalers saved successfully.")
    return model, history, scaler_X, scaler_y