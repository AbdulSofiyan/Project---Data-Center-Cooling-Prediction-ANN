
from backend.app.services.feature_service import FeatureService
from backend.app.services.prediction_service import predict_temperature


class AutomaticPredictionService:

    def __init__(self):
        self.feature_service = FeatureService()

    def predict_from_sensor(self, reading):

        # Generate all 25 model features
        features = self.feature_service.create_features(reading)

        if len(features) != 25:
            raise ValueError(
                f"Expected 25 features, received {len(features)}"
            )

        # Generate prediction using trained model
        predicted_temp = predict_temperature(features)

        # Add current reading to history for the next prediction
        self.feature_service.update_history(reading)

        return {
            "timestamp": reading["timestamp"],
            "actual_inlet_temp": reading["inlet_temp"],
            "predicted_temperature": round(predicted_temp, 4),
            "prediction_horizon": "30 minutes",
            "model_name": "Linear Regression"
        }
