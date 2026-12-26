import { Activity, Check, ChevronRight, RefreshCw, WifiOff } from "lucide-react";
import { useLocation } from "react-router-dom";
import { NAV_ITEMS } from "../constants";
import { formatDateTime } from "../utils/formatters";

export default function Topbar({
  health,
  healthError,
  refreshing,
  lastUpdated,
  onRefresh,
}) {
  const { pathname } = useLocation();
  const currentPage = NAV_ITEMS.find((item) => item.path === pathname);
  const connected = health?.status === "healthy";
  const pending = !health && !healthError;

  return (
    <header className="topbar">
      <div className="topbar-title-block">
        <div className="breadcrumbs">
          <span>Operations</span>
          <ChevronRight size={13} />
          <strong>{currentPage?.label || "Overview"}</strong>
        </div>
        <h2>{currentPage?.label || "Overview"}</h2>
      </div>
      <div className="topbar-controls">
        <div className={`connection-pill ${connected ? "connection-online" : ""} ${pending ? "connection-pending" : ""}`}>
          <span className="connection-dot" />
          <span>{connected ? "API connected" : pending ? "Connecting" : "API offline"}</span>
        </div>
        <div className="last-updated">
          <span>Last sync</span>
          <strong>{lastUpdated ? formatDateTime(lastUpdated) : "Not synced"}</strong>
        </div>
        <button
          type="button"
          className="refresh-button"
          onClick={onRefresh}
          disabled={refreshing}
          aria-label="Refresh dashboard data"
        >
          <RefreshCw size={15} className={refreshing ? "spin" : ""} />
          <span>Refresh</span>
        </button>
        <div className="topbar-status-icon" aria-label={connected ? "Backend healthy" : "Backend not connected"}>
          {connected ? <Check size={16} /> : healthError ? <WifiOff size={16} /> : <Activity size={16} />}
        </div>
      </div>
    </header>
  );
}
