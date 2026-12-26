
import joblib
from backend.app.core.config import MODEL_PATH

model = None

def load_model():
    global model

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}"
        )

    model = joblib.load(MODEL_PATH)

    print("ML model loaded successfully!")

    return model


def get_model():
    if model is None:
        return load_model()

    return model
