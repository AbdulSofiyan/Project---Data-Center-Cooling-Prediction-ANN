import { useState } from "react";
import { Activity, ArrowUpRight, CirclePlay, Clock3, Thermometer, Zap } from "lucide-react";
import toast from "react-hot-toast";
import { Link } from "react-router-dom";
import { coolingApi } from "../api/coolingApi";
import { getApiErrorMessage } from "../api/client";
import MetricCard from "../components/MetricCard";
import PageHeading from "../components/PageHeading";
import TemperatureChart from "../components/TemperatureChart";
import { useDashboardData } from "../hooks/useDashboardData";
import { formatDateTime, formatNumber, formatTemperature, getTimestamp } from "../utils/formatters";

export default function Monitoring() {
  const { sensorPredictions, errors, loading, refreshAll } = useDashboardData();
  const [running, setRunning] = useState(false);
  const [lastGenerated, setLastGenerated] = useState(null);
  const [actionError, setActionError] = useState("");
  const latest = lastGenerated || sensorPredictions[0];
  const chartData = [...sensorPredictions]
    .sort((a, b) => new Date(getTimestamp(a)).getTime() - new Date(getTimestamp(b)).getTime())
    .slice(-30)
    .map((row) => ({ ...row, timestamp: getTimestamp(row) }));

  async function generatePrediction() {
    setRunning(true);
    setActionError("");
    try {
      const result = await coolingApi.createSensorPrediction();
      setLastGenerated({
        ...result.sensor_data,
        ...result.prediction,
      });
      toast.success("Sensor reading and forecast saved by the backend.");
      await refreshAll();
    } catch (error) {
      const message = getApiErrorMessage(error);
      setActionError(message);
      toast.error(message);
    } finally {
      setRunning(false);
    }
  }

  return (
    <>
      <PageHeading
        eyebrow="SENSOR OPERATIONS"
        title="Live monitoring"
        description="Review recorded sensor snapshots and request a new backend-generated reading and forecast."
        actions={
          <button
            type="button"
            className="button-primary"
            onClick={generatePrediction}
            disabled={running}
          >
            <CirclePlay size={16} />
            {running ? "Generating…" : "Generate sensor prediction"}
          </button>
        }
      />

      <div className="notice-info inline-notice">
        <Activity size={17} />
        <span>
          The API simulates a reading from the dataset’s latest values and saves it with a forecast. This action is user-triggered; the frontend does not fabricate or automatically submit sensor readings.
        </span>
      </div>
      {actionError && (
        <div className="inline-notice notice-error" role="alert">
          <Activity size={17} /><span>Sensor prediction failed: {actionError}</span>
        </div>
      )}
      {errors.sensor && (
        <div className="inline-notice notice-warning" role="status">
          <Activity size={17} /><span>Sensor history is unavailable: {errors.sensor}</span>
        </div>
      )}

      <section className="metric-grid monitoring-metrics">
        <MetricCard
          title="Latest inlet"
          value={formatNumber(latest?.inlet_temp)}
          unit="°C"
          description={latest ? `Record time · ${formatDateTime(latest.timestamp || latest.created_at)}` : "No recorded sensor value"}
          icon={Thermometer}
          tone="cyan"
          loading={loading && !lastGenerated}
          unavailable={!latest}
        />
        <MetricCard
          title="Latest outlet"
          value={formatNumber(latest?.outlet_temp)}
          unit="°C"
          description={latest ? "Recorded with the sensor forecast" : "No recorded sensor value"}
          icon={Activity}
          tone="blue"
          loading={loading && !lastGenerated}
          unavailable={!latest}
        />
        <MetricCard
          title="Power consumption"
          value={formatNumber(latest?.power_consumption)}
          description={latest ? "Unit not specified by API" : "No recorded sensor value"}
          icon={Zap}
          tone="amber"
          loading={loading && !lastGenerated}
          unavailable={!latest}
        />
        <MetricCard
          title="30-minute forecast"
          value={formatNumber(latest?.predicted_temperature)}
          unit="°C"
          description={latest?.model_name || "No forecast returned"}
          icon={Clock3}
          tone="violet"
          loading={loading && !lastGenerated}
          unavailable={!latest}
        />
      </section>

      <section className="panel chart-panel monitoring-chart-panel">
        <div className="panel-title-row">
          <div>
            <h3>Sensor record timeline</h3>
            <p>Latest API history · recorded inlet and paired forecast</p>
          </div>
          <Link className="panel-link" to="/history">View all records <ArrowUpRight size={14} /></Link>
        </div>
        <TemperatureChart data={chartData} />
        <div className="chart-footnote">
          A future measured target is not included in the API response. The chart therefore shows forecasts beside their source readings, not forecast accuracy.
        </div>
      </section>

      {latest && (
        <section className="panel latest-reading-panel">
          <div className="panel-title-row">
            <div><h3>Most recent response</h3><p>Returned by <code>POST /api/sensor/predict</code> or sensor history</p></div>
            {latest.model_name && <span className="record-tag">{latest.model_name}</span>}
          </div>
          <div className="reading-strip">
            <div><span>Recorded at</span><strong>{formatDateTime(latest.timestamp || latest.created_at)}</strong></div>
            <div><span>Inlet reading</span><strong>{formatTemperature(latest.inlet_temp ?? latest.actual_inlet_temp)}</strong></div>
            <div><span>Forecast</span><strong>{formatTemperature(latest.predicted_temperature)}</strong></div>
            <div><span>Horizon</span><strong>{latest.prediction_horizon || "Not supplied"}</strong></div>
          </div>
        </section>
      )}
    </>
  );
}
