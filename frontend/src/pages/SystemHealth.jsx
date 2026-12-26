import { Activity, Check, CircleHelp, Database, HeartPulse, Server, WifiOff } from "lucide-react";
import PageHeading from "../components/PageHeading";
import { useDashboardData } from "../hooks/useDashboardData";
import { getApiBaseUrl } from "../api/client";

function EndpointStatus({ title, endpoint, error, loading, icon: Icon }) {
  const ok = !loading && !error;
  return (
    <div className="endpoint-row">
      <div className="endpoint-icon"><Icon size={17} /></div>
      <div className="endpoint-copy">
        <strong>{title}</strong>
        <code>{endpoint}</code>
      </div>
      <span className={`endpoint-state ${ok ? "endpoint-ok" : loading ? "endpoint-pending" : "endpoint-failed"}`}>
        <span className="connection-dot" />{ok ? "Responding" : loading ? "Checking" : "Unavailable"}
      </span>
      {!ok && !loading && <span className="endpoint-error">{error}</span>}
    </div>
  );
}

export default function SystemHealth() {
  const { health, errors, loading } = useDashboardData();
  const healthy = health?.status === "healthy";

  return (
    <>
      <PageHeading
        eyebrow="SERVICE STATUS"
        title="System health"
        description="Health and endpoint status based on the configured API responses."
      />

      <section className={`health-summary ${healthy ? "health-summary-ok" : "health-summary-down"}`}>
        <div className="health-summary-icon">{healthy ? <HeartPulse size={23} /> : <WifiOff size={23} />}</div>
        <div>
          <span>Backend health endpoint</span>
          <strong>{healthy ? "Healthy" : loading ? "Checking service…" : "Not confirmed healthy"}</strong>
          <p>{health?.message || errors.health || "Waiting for a response from /api/health."}</p>
        </div>
        <span className={`health-summary-badge ${healthy ? "badge-ok" : ""}`}>
          <span className="connection-dot" />{healthy ? "Operational" : "Unknown"}
        </span>
      </section>

      <section className="panel endpoint-panel">
        <div className="panel-title-row">
          <div><h3>API endpoints</h3><p>These are the existing routes inspected in the FastAPI application.</p></div>
          <span className="record-tag">CONFIGURED API</span>
        </div>
        <div className="endpoint-list">
          <EndpointStatus title="Backend health" endpoint="GET /api/health" error={errors.health} loading={loading} icon={HeartPulse} />
          <EndpointStatus title="Manual prediction history" endpoint="GET /api/predictions" error={errors.manual} loading={loading} icon={Activity} />
          <EndpointStatus title="Sensor prediction history" endpoint="GET /api/sensor/predictions" error={errors.sensor} loading={loading} icon={Server} />
        </div>
      </section>

      <section className="content-grid health-info-grid">
        <article className="panel info-card">
          <div className="info-card-icon"><Database size={18} /></div>
          <h3>Database diagnostics</h3>
          <p>The backend uses SQLite for prediction history. No database-status or connectivity diagnostic endpoint is currently exposed, so database health cannot be independently confirmed here.</p>
        </article>
        <article className="panel info-card">
          <div className="info-card-icon"><CircleHelp size={18} /></div>
          <h3>Monitoring scope</h3>
          <p>The current API reports service health and prediction history. It does not expose host CPU, memory, model-serving latency, sensor freshness thresholds, or infrastructure metrics.</p>
        </article>
      </section>

      <div className="api-address-card">
        <span>Configured API base URL</span>
        <code>{getApiBaseUrl()}</code>
        <span className="api-base-note">Adjust this locally in Settings.</span>
      </div>
    </>
  );
}
