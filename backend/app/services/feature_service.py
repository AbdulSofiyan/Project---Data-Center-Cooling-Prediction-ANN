
import pandas as pd

from backend.app.core.config import PROJECT_ROOT


class FeatureService:

    def __init__(self):

        data_path = PROJECT_ROOT / "data/processed/cooling_sensor_data.csv"

        df = pd.read_csv(data_path, parse_dates=["timestamp"])

        required_columns = [
            "timestamp",
            "inlet_temp",
            "outlet_temp",
            "power_consumption"
        ]

        self.history = df[required_columns].tail(6).copy()

        if len(self.history) < 6:
            raise ValueError("At least 6 historical readings are required.")

    def create_features(self, reading):

        timestamp = pd.to_datetime(reading["timestamp"])

        features = {
            "inlet_temp": reading["inlet_temp"],
            "outlet_temp": reading["outlet_temp"],
            "power_consumption": reading["power_consumption"],
            "hour": timestamp.hour,
            "day": timestamp.day,
            "month": timestamp.month,
            "day_of_week": timestamp.dayofweek
        }

        sensor_columns = [
            "inlet_temp",
            "outlet_temp",
            "power_consumption"
        ]

        # Lag features: previous 1, 2, 3 and 6 readings
        for lag in [1, 2, 3, 6]:

            previous = self.history.iloc[-lag]

            for column in sensor_columns:

                if column == "power_consumption":
                    feature_name = f"power_lag_{lag}"
                else:
                    feature_name = f"{column}_lag_{lag}"

                features[feature_name] = float(previous[column])

        # Rolling means from previous readings only
        for window in [3, 6]:

            previous_rows = self.history.tail(window)

            for column in sensor_columns:

                if column == "power_consumption":
                    feature_name = f"power_rolling_mean_{window}"
                else:
                    feature_name = f"{column}_rolling_mean_{window}"

                features[feature_name] = float(
                    previous_rows[column].mean()
                )

        return features

    def update_history(self, reading):

        new_row = pd.DataFrame([{
            "timestamp": pd.to_datetime(reading["timestamp"]),
            "inlet_temp": reading["inlet_temp"],
            "outlet_temp": reading["outlet_temp"],
            "power_consumption": reading["power_consumption"]
        }])

        self.history = pd.concat(
            [self.history, new_row],
            ignore_index=True
        ).tail(6)

