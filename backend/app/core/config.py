
import os
from pathlib import Path
from dotenv import load_dotenv

# Locate project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Load environment variables
load_dotenv(PROJECT_ROOT / "backend" / ".env")

PROJECT_NAME = os.getenv(
    "PROJECT_NAME",
    "Data Center Cooling Predictor"
)

API_VERSION = os.getenv("API_VERSION", "1.0.0")

# Model path
MODEL_PATH = PROJECT_ROOT / os.getenv(
    "MODEL_PATH",
    "ml/artifacts/linear_regression.pkl"
)

# Database path
DATABASE_PATH = PROJECT_ROOT / os.getenv(
    "DATABASE_PATH",
    "backend/cooling_predictions.db"
)

print("Project root:", PROJECT_ROOT)
print("Model path:", MODEL_PATH)
print("Database path:", DATABASE_PATH)
