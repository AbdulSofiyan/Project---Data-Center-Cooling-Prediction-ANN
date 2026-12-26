
from backend.app.database.db import (
    create_table,
    create_sensor_predictions_table
)
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.app.api.routes import router
from backend.app.models.model_loader import load_model
from backend.app.core.config import PROJECT_NAME, API_VERSION


@asynccontextmanager
async def lifespan(app: FastAPI):

    create_table()
    create_sensor_predictions_table()
    load_model()

    print("Backend startup completed!")

    yield

    print("Backend shutting down!")


app = FastAPI(
    title=PROJECT_NAME,
    version=API_VERSION,
    description="Data Center Cooling Temperature Prediction API",
    lifespan=lifespan
)

# Allow React frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")
