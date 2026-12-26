from tensorflow.keras.callbacks import EarlyStopping, ReduceLROnPlateau, ModelCheckpoint
from pathlib import Path

def get_callbacks(model_dir: Path):
    model_dir.mkdir(parents=True, exist_ok=True)

    early_stop = EarlyStopping(
        monitor="val_loss",
        patience=12,
        restore_best_weights=True,
        verbose=1
    )

    reduce_lr = ReduceLROnPlateau(
        monitor="val_loss",
        factor=0.5,
        patience=5,
        min_lr=1e-6,
        verbose=1
    )

    checkpoint = ModelCheckpoint(
        filepath=str(model_dir / "best_cooling_ann.keras"),
        monitor="val_loss",
        save_best_only=True,
        verbose=1
    )

    return [early_stop, reduce_lr, checkpoint]