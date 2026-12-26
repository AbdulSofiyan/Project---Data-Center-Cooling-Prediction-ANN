
from pydantic import BaseModel, Field

class PredictionInput(BaseModel):
    inlet_temp: float
    outlet_temp: float
    power_consumption: float

    hour: int = Field(ge=0, le=23)
    day: int = Field(ge=1, le=31)
    month: int = Field(ge=1, le=12)
    day_of_week: int = Field(ge=0, le=6)

    inlet_temp_lag_1: float
    outlet_temp_lag_1: float
    power_lag_1: float

    inlet_temp_lag_2: float
    outlet_temp_lag_2: float
    power_lag_2: float

    inlet_temp_lag_3: float
    outlet_temp_lag_3: float
    power_lag_3: float

    inlet_temp_lag_6: float
    outlet_temp_lag_6: float
    power_lag_6: float

    inlet_temp_rolling_mean_3: float
    outlet_temp_rolling_mean_3: float
    power_rolling_mean_3: float

    inlet_temp_rolling_mean_6: float
    outlet_temp_rolling_mean_6: float
    power_rolling_mean_6: float


class PredictionResponse(BaseModel):
    predicted_temperature: float
    prediction_horizon: str
    model_name: str

from pydantic import BaseModel, Field

class PredictionInput(BaseModel):
    inlet_temp: float
    outlet_temp: float
    power_consumption: float

    hour: int = Field(ge=0, le=23)
    day: int = Field(ge=1, le=31)
    month: int = Field(ge=1, le=12)
    day_of_week: int = Field(ge=0, le=6)

    inlet_temp_lag_1: float
    outlet_temp_lag_1: float
    power_lag_1: float

    inlet_temp_lag_2: float
    outlet_temp_lag_2: float
    power_lag_2: float

    inlet_temp_lag_3: float
    outlet_temp_lag_3: float
    power_lag_3: float

    inlet_temp_lag_6: float
    outlet_temp_lag_6: float
    power_lag_6: float

    inlet_temp_rolling_mean_3: float
    outlet_temp_rolling_mean_3: float
    power_rolling_mean_3: float

    inlet_temp_rolling_mean_6: float
    outlet_temp_rolling_mean_6: float
    power_rolling_mean_6: float


class PredictionResponse(BaseModel):
    predicted_temperature: float
    prediction_horizon: str
    model_name: str
