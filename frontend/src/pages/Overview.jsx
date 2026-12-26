import {
  Activity,
  ArrowUpRight,
  Clock3,
  Cpu,
  Gauge,
  Server,
  Thermometer,
  Zap,
} from "lucide-react";
import { Link } from "react-router-dom";
import MetricCard from "../components/MetricCard";
import PageHeading from "../components/PageHeading";
import TemperatureChart from "../components/TemperatureChart";
import { useDashboardData } from "../hooks/useDashboardData";
import { formatDateTime, formatNumber, formatTemperature, getTimestamp } from "../utils/formatters";

function PanelTitle({ title, subtitle, action }) {
  return (
    <div className="panel-title-row">
      <div>
        <h3>{title}</h3>
        {subtitle && <p>{subtitle}</p>}
      </div>
      {action}
    </div>
  );
}

export default function Overview() {
  const {
    health,
    manualPredictions,
    sensorPredictions,
    errors,
    loading,
  } = useDashboardData();
  const latest = sensorPredictions[0];
  const recordCount = errors.manual || errors.sensor
    ? null
    : manualPredictions.length + sensorPredictions.length;
  const chartData = [...sensorPredictions]
    .sort((a, b) => new Date(getTimestamp(a)).getTime() - new Date(getTimestamp(b)).getTime())
    .slice(-18)
    .map((row) => ({
      ...row,
      timestamp: getTimestamp(row),
    }));

  return (
    <>
      <PageHeading
        eyebrow="CONTROL ROOM / OVERVIEW"
        title="Cooling operations"
        description="A clear view of sensor conditions and recorded 30-minute forecasts."
        actions={
          <span className={`system-chip ${health?.status === "healthy" ? "system-chip-ok" : "system-chip-muted"}`}>
            <span className="connection-dot" />
            {health?.status === "healthy" ? "System operational" : "System status unavailable"}
          </span>
        }
      />

      <div className="section-label"><span>LIVE SNAPSHOT</span><span className="section-rule" /></div>
      <section className="metric-grid" aria-label="Cooling metrics">
        <MetricCard
          title="Inlet temperature"
          value={formatNumber(latest?.inlet_temp)}
          unit="°C"
          description={latest ? `Latest sensor record · ${formatDateTime(latest.timestamp)}` : "No sensor reading recorded"}
          icon={Thermometer}
          tone="cyan"
          loading={loading}
          unavailable={!latest}
        />
        <MetricCard
          title="Outlet temperature"
          value={formatNumber(latest?.outlet_temp)}
          unit="°C"
          description={latest ? "From latest sensor prediction record" : "No sensor reading recorded"}
          icon={Activity}
          tone="blue"
          loading={loading}
          unavailable={!latest}
        />
        <MetricCard
          title="Power consumption"
          value={formatNumber(latest?.power_consumption)}
          description={latest ? "API does not specify a unit" : "No sensor reading recorded"}
          icon={Zap}
          tone="amber"
          loading={loading}
          unavailable={!latest}
        />
        <MetricCard
          title="Predicted inlet temperature"
          value={formatNumber(latest?.predicted_temperature)}
          unit="°C"
          description={latest?.model_name || "Forecast from latest sensor record"}
          icon={Gauge}
          tone="violet"
          loading={loading}
          unavailable={!latest}
        />
        <MetricCard
          title="Prediction horizon"
          value={latest?.prediction_horizon || "—"}
          description={latest ? "Reported by the prediction API" : "Available with a sensor forecast"}
          icon={Clock3}
          tone="green"
          loading={loading}
          unavailable={!latest}
        />
        <MetricCard
          title="Prediction records"
          value={recordCount === null ? "—" : formatNumber(recordCount, 0)}
          description={recordCount === null ? "History endpoint unavailable" : "Manual and sensor history"}
          icon={Server}
          tone="slate"
          loading={loading}
          unavailable={recordCount === null}
        />
      </section>

      {(errors.health || errors.manual || errors.sensor) && (
        <div className="inline-notice notice-warning" role="status">
          <WifiWarning />
          <span>
            Some API data could not be loaded. Values marked unavailable are not inferred.
            {errors.sensor && ` Sensor history: ${errors.sensor}`}
            {errors.manual && ` Manual history: ${errors.manual}`}
          </span>
        </div>
      )}

      <section className="content-grid overview-grid">
        <article className="panel chart-panel">
          <PanelTitle
            title="Recorded inlet & forecast"
            subtitle="Sensor readings and model output returned by the backend"
            action={<Link className="panel-link" to="/analytics">View analytics <ArrowUpRight size={14} /></Link>}
          />
          <TemperatureChart data={chartData} compact />
          <div className="chart-footnote">
            Forecasts are plotted at the source-record time. A later measured target is not exposed by the API, so forecast accuracy is not calculated.
          </div>
        </article>
        <aside className="panel status-panel">
          <PanelTitle title="Platform status" subtitle="Based on available API health response" />
          <div className={`health-hero ${health?.status === "healthy" ? "health-hero-ok" : ""}`}>
            <div className="health-hero-icon"><Cpu size={21} /></div>
            <div>
              <span>API service</span>
              <strong>{health?.status === "healthy" ? "Healthy" : "Unavailable"}</strong>
            </div>
            <span className={`health-indicator ${health?.status === "healthy" ? "health-indicator-ok" : ""}`} />
          </div>
          <div className="status-detail">
            <span>Service response</span>
            <strong>{health?.message || errors.health || "Waiting for health check"}</strong>
          </div>
          <div className="status-detail">
            <span>Prediction method</span>
            <strong>{latest?.model_name || "Reported with each forecast"}</strong>
          </div>
          <div className="status-detail">
            <span>Latest sensor record</span>
            <strong>{latest ? formatDateTime(latest.timestamp || latest.created_at) : "No record available"}</strong>
          </div>
          <Link to="/health" className="text-link">View system health <ArrowUpRight size={14} /></Link>
        </aside>
      </section>

      <section className="panel recent-panel">
        <PanelTitle
          title="Recent sensor predictions"
          subtitle="Latest records returned by the sensor history endpoint"
          action={<Link className="panel-link" to="/history">Open history <ArrowUpRight size={14} /></Link>}
        />
        {sensorPredictions.length ? (
          <div className="recent-list">
            {sensorPredictions.slice(0, 4).map((row, index) => (
              <div className="recent-row" key={row.id ?? `${row.timestamp}-${index}`}>
                <div className="recent-row-icon"><Thermometer size={16} /></div>
                <div className="recent-row-main">
                  <strong>{formatTemperature(row.inlet_temp)} <span className="muted-inline">inlet</span></strong>
                  <span>{formatDateTime(row.timestamp || row.created_at)}</span>
                </div>
                <div className="recent-row-forecast">
                  <span>30 min forecast</span>
                  <strong>{formatTemperature(row.predicted_temperature)}</strong>
                </div>
                <span className="record-tag">SENSOR</span>
              </div>
            ))}
          </div>
        ) : (
          <div className="empty-inline">
            <Activity size={18} />
            <span>{errors.sensor || "No automatic sensor predictions have been recorded."}</span>
            <Link to="/monitoring" className="text-link">Open monitoring <ArrowUpRight size={14} /></Link>
          </div>
        )}
      </section>
    </>
  );
}

function WifiWarning() {
  return <Activity size={17} aria-hidden="true" />;
}
