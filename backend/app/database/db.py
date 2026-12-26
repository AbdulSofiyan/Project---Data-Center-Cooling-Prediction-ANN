
import sqlite3
from backend.app.core.config import DATABASE_PATH

def get_connection():
    DATABASE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def create_table():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            inlet_temp REAL NOT NULL,
            outlet_temp REAL NOT NULL,
            power_consumption REAL NOT NULL,
            predicted_temperature REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("SQLite database initialized!")

def create_sensor_predictions_table():

    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS sensor_predictions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            inlet_temp REAL NOT NULL,
            outlet_temp REAL NOT NULL,
            power_consumption REAL NOT NULL,
            predicted_temperature REAL NOT NULL,
            prediction_horizon TEXT NOT NULL,
            model_name TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    print("Sensor predictions table initialized!")


def save_sensor_prediction(reading, prediction):

    connection = get_connection()

    connection.execute("""
        INSERT INTO sensor_predictions (
            timestamp,
            inlet_temp,
            outlet_temp,
            power_consumption,
            predicted_temperature,
            prediction_horizon,
            model_name
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        reading["timestamp"],
        reading["inlet_temp"],
        reading["outlet_temp"],
        reading["power_consumption"],
        prediction["predicted_temperature"],
        prediction["prediction_horizon"],
        prediction["model_name"]
    ))

    connection.commit()
    connection.close()


def get_sensor_predictions():

    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM sensor_predictions
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]
