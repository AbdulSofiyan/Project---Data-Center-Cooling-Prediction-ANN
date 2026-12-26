
from backend.app.services.sensor_simulator import sensor
from backend.app.services.automatic_prediction_service import (
    AutomaticPredictionService
)

prediction_service = AutomaticPredictionService()

for i in range(5):

    print(f"\nReading {i + 1}")

    reading = sensor.generate_reading()

    print("Sensor data:", reading)

    result = prediction_service.predict_from_sensor(reading)

    print("Prediction:", result)
