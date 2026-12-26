


import random
import pandas as pd

from backend.app.core.config import PROJECT_ROOT


class SensorSimulator:

    def __init__(self):
        data_path = PROJECT_ROOT / "data/processed/cooling_sensor_data.csv"
        df = pd.read_csv(data_path)

        last_reading = df.iloc[-1]

        self.inlet_temp = float(last_reading["inlet_temp"])
        self.outlet_temp = float(last_reading["outlet_temp"])
        self.power_consumption = float(last_reading["power_consumption"])

        self.timestamp = pd.to_datetime(last_reading["timestamp"])

    def generate_reading(self):

        self.inlet_temp += random.uniform(-0.3, 0.3)
        self.outlet_temp += random.uniform(-0.4, 0.4)
        self.power_consumption += random.uniform(-2, 2)

        # Dataset readings are 10 minutes apart
        self.timestamp += pd.Timedelta(minutes=10)

        return {
            "timestamp": self.timestamp.isoformat(),
            "inlet_temp": round(self.inlet_temp, 2),
            "outlet_temp": round(self.outlet_temp, 2),
            "power_consumption": round(self.power_consumption, 2)
        }


sensor = SensorSimulator()
