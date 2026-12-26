from backend.app.services.sensor_simulator import sensor

from backend.app.services.automatic_prediction_service import (
    AutomaticPredictionService
)

from backend.app.database.db import (
    create_sensor_predictions_table,
    save_sensor_prediction,
    get_sensor_predictions
)
from fastapi import APIRouter, HTTPException

from backend.app.schemas.prediction import (
    PredictionInput,
    PredictionResponse
)

from backend.app.services.prediction_service import (
    predict_temperature
)

from backend.app.database.db import get_connection

router = APIRouter()

automatic_prediction_service = AutomaticPredictionService()
@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "Cooling Predictor API is running"
    }


@router.post(
    "/predict",
    response_model=PredictionResponse
)
def predict(data: PredictionInput):

    try:
        input_data = data.model_dump()

        predicted_temp = predict_temperature(input_data)

        connection = get_connection()

        connection.execute("""
            INSERT INTO predictions (
                inlet_temp,
                outlet_temp,
                power_consumption,
                predicted_temperature
            )
            VALUES (?, ?, ?, ?)
        """, (
            data.inlet_temp,
            data.outlet_temp,
            data.power_consumption,
            predicted_temp
        ))

        connection.commit()
        connection.close()

        return PredictionResponse(
            predicted_temperature=round(predicted_temp, 4),
            prediction_horizon="30 minutes",
            model_name="Linear Regression"
        )

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@router.get("/predictions")
def get_predictions():

    connection = get_connection()

    rows = connection.execute("""
        SELECT * FROM predictions
        ORDER BY id DESC
    """).fetchall()

    connection.close()

    return [dict(row) for row in rows]
@router.post("/sensor/predict")
def automatic_sensor_prediction():

    try:
        # Generate simulated sensor reading
        reading = sensor.generate_reading()

        # Predict temperature using all 25 features
        prediction = automatic_prediction_service.predict_from_sensor(
            reading
        )

        # Save result in SQLite
        save_sensor_prediction(reading, prediction)

        return {
            "status": "success",
            "sensor_data": reading,
            "prediction": prediction
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@router.get("/sensor/predictions")
def sensor_prediction_history():

    try:
        history = get_sensor_predictions()

        return {
            "total_records": len(history),
            "predictions": history
        }

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))