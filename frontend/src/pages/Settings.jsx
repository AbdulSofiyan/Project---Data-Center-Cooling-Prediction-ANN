import { useState } from "react";
import { Check, RotateCcw, Save, Settings2 } from "lucide-react";
import toast from "react-hot-toast";
import PageHeading from "../components/PageHeading";
import { coolingApi } from "../api/coolingApi";
import {
  DEFAULT_API_BASE_URL,
  getApiBaseUrl,
  getApiErrorMessage,
  resetApiBaseUrl,
  saveApiBaseUrl,
} from "../api/client";
import { useDashboardData } from "../hooks/useDashboardData";

export default function Settings() {
  const { refreshAll } = useDashboardData();
  const [apiUrl, setApiUrl] = useState(getApiBaseUrl);
  const [saving, setSaving] = useState(false);
  const [connection, setConnection] = useState(null);

  async function saveAndCheck(event) {
    event.preventDefault();
    setSaving(true);
    setConnection(null);
    try {
      const saved = saveApiBaseUrl(apiUrl);
      setApiUrl(saved);
      const response = await coolingApi.getHealth();
      const ok = response.status === "healthy";
      setConnection({
        ok,
        message: response.message || response.status,
      });
      if (ok) {
        toast.success("API URL saved and backend health check passed.");
        await refreshAll();
      } else {
        toast.error(`Health endpoint returned status: ${response.status}`);
      }
    } catch (error) {
      const message = getApiErrorMessage(error);
      setConnection({ ok: false, message });
      toast.error(message);
    } finally {
      setSaving(false);
    }
  }

  function restoreDefault() {
    try {
      const value = resetApiBaseUrl();
      setApiUrl(value);
      setConnection(null);
      toast.success("Default API URL restored.");
    } catch (error) {
      toast.error(getApiErrorMessage(error));
    }
  }

  return (
    <>
      <PageHeading
        eyebrow="PREFERENCES"
        title="Settings"
        description="Configure the API address used by this browser. The value is stored locally, not sent to an account service."
      />

      <section className="panel settings-panel">
        <div className="settings-title">
          <div className="settings-icon"><Settings2 size={19} /></div>
          <div><h3>Backend connection</h3><p>API requests use the base URL below with the existing /api routes.</p></div>
        </div>
        <form className="settings-form" onSubmit={saveAndCheck}>
          <label className="field-control">
            <span>API base URL</span>
            <input
              type="url"
              value={apiUrl}
              onChange={(event) => setApiUrl(event.target.value)}
              placeholder="http://127.0.0.1:8000"
              required
            />
            <small className="field-hint">Default: {DEFAULT_API_BASE_URL}</small>
          </label>
          <div className="settings-actions">
            <button type="button" className="button-secondary" onClick={restoreDefault}>
              <RotateCcw size={15} /> Restore default
            </button>
            <button type="submit" className="button-primary" disabled={saving}>
              {saving ? <span className="button-loader" /> : <Save size={15} />}
              {saving ? "Checking…" : "Save & test connection"}
            </button>
          </div>
        </form>
        {connection && (
          <div className={`inline-notice ${connection.ok ? "notice-success" : "notice-error"}`} role="status">
            {connection.ok ? <Check size={17} /> : <Settings2 size={17} />}
            <span>{connection.message}</span>
          </div>
        )}
      </section>

      <section className="content-grid settings-info-grid">
        <article className="panel info-card">
          <h3>Browser-local preference</h3>
          <p>The saved API URL is stored in this browser’s local storage. It is not written to a frontend .env file and can be reset at any time.</p>
        </article>
        <article className="panel info-card">
          <h3>Cross-origin access</h3>
          <p>The backend currently allows the frontend origin <code>http://localhost:5173</code>. If using a different host or port, the backend’s CORS allowlist must also permit that origin.</p>
        </article>
      </section>
    </>
  );
}
