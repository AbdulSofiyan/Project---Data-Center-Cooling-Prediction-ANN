
import pandas as pd
from backend.app.models.model_loader import get_model

FEATURE_COLUMNS = [
    "inlet_temp",
    "outlet_temp",
    "power_consumption",
    "hour",
    "day",
    "month",
    "day_of_week",
    "inlet_temp_lag_1",
    "outlet_temp_lag_1",
    "power_lag_1",
    "inlet_temp_lag_2",
    "outlet_temp_lag_2",
    "power_lag_2",
    "inlet_temp_lag_3",
    "outlet_temp_lag_3",
    "power_lag_3",
    "inlet_temp_lag_6",
    "outlet_temp_lag_6",
    "power_lag_6",
    "inlet_temp_rolling_mean_3",
    "outlet_temp_rolling_mean_3",
    "power_rolling_mean_3",
    "inlet_temp_rolling_mean_6",
    "outlet_temp_rolling_mean_6",
    "power_rolling_mean_6"
]


def predict_temperature(input_data):

    model = get_model()

    input_df = pd.DataFrame(
        [input_data],
        columns=FEATURE_COLUMNS
    )

    prediction = model.predict(input_df)

    return float(prediction[0])
