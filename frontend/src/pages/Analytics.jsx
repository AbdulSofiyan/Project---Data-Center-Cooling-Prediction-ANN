import { useState } from "react";
import { ArrowUpRight, Braces, ChartNoAxesCombined, CircleHelp, Send } from "lucide-react";
import toast from "react-hot-toast";
import { Link } from "react-router-dom";
import { useDashboardData } from "../hooks/useDashboardData";
import { coolingApi } from "../api/coolingApi";
import { getApiErrorMessage } from "../api/client";
import PageHeading from "../components/PageHeading";
import TemperatureChart from "../components/TemperatureChart";
import { PREDICTION_GROUPS, PREDICTION_FIELDS } from "../constants";
import { formatDateTime, formatNumber, getTimestamp } from "../utils/formatters";

export default function Analytics() {
  const { sensorPredictions, manualPredictions, errors, loading, refreshAll } = useDashboardData();
  const [submitting, setSubmitting] = useState(false);
  const [result, setResult] = useState(null);
  const [requestError, setRequestError] = useState("");
  const chartData = [...sensorPredictions]
    .sort((a, b) => new Date(getTimestamp(a)).getTime() - new Date(getTimestamp(b)).getTime())
    .slice(-30)
    .map((row) => ({ ...row, timestamp: getTimestamp(row) }));

  async function submitPrediction(event) {
    event.preventDefault();
    setSubmitting(true);
    setRequestError("");
    setResult(null);

    const formData = new FormData(event.currentTarget);
    const payload = Object.fromEntries(
      PREDICTION_FIELDS.map((field) => [field.name, Number(formData.get(field.name))]),
    );

    if (Object.values(payload).some((value) => !Number.isFinite(value))) {
      setRequestError("Every feature must contain a valid number.");
      setSubmitting(false);
      return;
    }

    try {
      const response = await coolingApi.createManualPrediction(payload);
      setResult(response);
      toast.success("Manual prediction completed and recorded.");
      await refreshAll();
    } catch (error) {
      const message = getApiErrorMessage(error);
      setRequestError(message);
      toast.error(message);
    } finally {
      setSubmitting(false);
    }
  }

  return (
    <>
      <PageHeading
        eyebrow="MODEL OUTPUT"
        title="Prediction analytics"
        description="Explore recorded forecasts or submit a manual prediction using the backend’s complete feature schema."
        actions={<Link className="button-secondary" to="/history">Prediction history <ArrowUpRight size={15} /></Link>}
      />

      <section className="content-grid analytics-overview">
        <article className="panel chart-panel">
          <div className="panel-title-row">
            <div>
              <h3>Recorded inlet & forecast</h3>
              <p>Values returned in each automatic sensor record</p>
            </div>
            <span className="chart-record-count">{sensorPredictions.length} sensor records</span>
          </div>
          <TemperatureChart data={chartData} />
          <div className="chart-footnote">
            No later observed target or evaluation metrics are exposed by the current API. This view does not claim model accuracy.
          </div>
        </article>
        <article className="panel analytics-stat-panel">
          <div className="stat-panel-icon"><ChartNoAxesCombined size={19} /></div>
          <span className="eyebrow">AVAILABLE HISTORY</span>
          <strong>{loading ? "…" : sensorPredictions.length + manualPredictions.length}</strong>
          <span>Records across accessible history endpoints</span>
          {(errors.sensor || errors.manual) && (
            <p className="small-error">Some history may be unavailable: {errors.sensor || errors.manual}</p>
          )}
          <div className="stat-divider" />
          <div className="stat-source-row"><span>Automatic sensor records</span><b>{errors.sensor ? "—" : sensorPredictions.length}</b></div>
          <div className="stat-source-row"><span>Manual prediction records</span><b>{errors.manual ? "—" : manualPredictions.length}</b></div>
        </article>
      </section>

      <section className="panel manual-prediction-panel">
        <div className="panel-title-row manual-title">
          <div>
            <span className="eyebrow">MANUAL INFERENCE</span>
            <h3>Submit a model prediction</h3>
            <p>The existing <code>POST /api/predict</code> endpoint requires all 25 model features.</p>
          </div>
          <div className="api-contract-icon"><Braces size={18} /></div>
        </div>
        <div className="inline-notice notice-info schema-notice">
          <CircleHelp size={17} />
          <span>Enter the feature values you intend to predict from. No values are auto-filled or inferred; power units are not specified by the backend schema.</span>
        </div>

        <form onSubmit={submitPrediction}>
          <div className="feature-groups">
            {PREDICTION_GROUPS.map((group) => (
              <fieldset className="feature-group" key={group.title}>
                <legend>{group.title}</legend>
                <p>{group.description}</p>
                <div className="feature-grid">
                  {group.fields.map((field) => (
                    <label className="field-control" key={field.name}>
                      <span>
                        {field.label}
                        {field.unit && <small>{field.unit}</small>}
                      </span>
                      <input
                        name={field.name}
                        type="number"
                        step={field.integer ? "1" : "any"}
                        min={field.min}
                        max={field.max}
                        required
                      />
                      {field.hint && <small className="field-hint">{field.hint}</small>}
                    </label>
                  ))}
                </div>
              </fieldset>
            ))}
          </div>

          {requestError && <div className="inline-notice notice-error" role="alert">{requestError}</div>}
          <div className="form-actions">
            <span><CircleHelp size={15} /> 25 required numeric features · values are sent to the configured backend</span>
            <button type="submit" className="button-primary" disabled={submitting}>
              <Send size={15} /> {submitting ? "Predicting…" : "Run prediction"}
            </button>
          </div>
        </form>

        {result && (
          <div className="prediction-result" role="status">
            <div className="result-mark"><ChartNoAxesCombined size={19} /></div>
            <div>
              <span className="eyebrow">PREDICTION RESULT</span>
              <strong>{formatNumber(result.predicted_temperature)} °C</strong>
              <p>{result.prediction_horizon} horizon <span>·</span> {result.model_name}</p>
            </div>
            <span className="result-saved">Saved to prediction history</span>
            <Link to="/history" className="text-link">View record <ArrowUpRight size={14} /></Link>
          </div>
        )}
      </section>

      <p className="muted-note">
        Manual prediction history records the measured inputs and result. The API does not provide timestamps for model training runs or model-evaluation metrics.
        {manualPredictions.length > 0 && ` ${manualPredictions.length} manual records are currently available.`}
      </p>
    </>
  );
}
