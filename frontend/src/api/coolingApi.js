import apiClient from "./client";

function requireArray(value, endpoint) {
  if (!Array.isArray(value)) {
    throw new Error(`${endpoint} returned an unexpected response.`);
  }
  return value;
}

export const coolingApi = {
  async getHealth() {
    const { data } = await apiClient.get("/api/health");
    if (!data || typeof data.status !== "string") {
      throw new Error("/api/health returned an unexpected response.");
    }
    return data;
  },

  async getManualPredictions() {
    const { data } = await apiClient.get("/api/predictions");
    return requireArray(data, "/api/predictions");
  },

  async getSensorPredictions() {
    const { data } = await apiClient.get("/api/sensor/predictions");
    if (!data || !Array.isArray(data.predictions)) {
      throw new Error("/api/sensor/predictions returned an unexpected response.");
    }
    return data;
  },

  async createManualPrediction(payload) {
    const { data } = await apiClient.post("/api/predict", payload);
    if (
      !data ||
      !Number.isFinite(Number(data.predicted_temperature)) ||
      typeof data.prediction_horizon !== "string" ||
      typeof data.model_name !== "string"
    ) {
      throw new Error("/api/predict returned an unexpected response.");
    }
    return data;
  },

  async createSensorPrediction() {
    const { data } = await apiClient.post("/api/sensor/predict");
    if (!data?.sensor_data || !data?.prediction) {
      throw new Error("/api/sensor/predict returned an unexpected response.");
    }
    return data;
  },
};
