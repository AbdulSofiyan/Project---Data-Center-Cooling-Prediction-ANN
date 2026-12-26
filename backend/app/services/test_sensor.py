
from backend.app.services.sensor_simulator import sensor

for i in range(5):
    reading = sensor.generate_reading()
    print(reading)