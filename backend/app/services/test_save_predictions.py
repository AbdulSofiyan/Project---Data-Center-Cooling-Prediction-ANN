
from backend.app.services.sensor_simulator import sensor

from backend.app.services.automatic_prediction_service import (
    AutomaticPredictionService
)

from backend.app.database.db import (
    create_sensor_predictions_table,
    save_sensor_prediction,
    get_sensor_predictions
)


create_sensor_predictions_table()

prediction_service = AutomaticPredictionService()

for i in range(5):

    reading = sensor.generate_reading()

    prediction = prediction_service.predict_from_sensor(reading)

    save_sensor_prediction(reading, prediction)

    print(f"\nReading {i + 1}")
    print("Sensor:", reading)
    print("Prediction:", prediction)


print("\n========== DATABASE HISTORY ==========")

history = get_sensor_predictions()

for record in history[:5]:
    print(record)
