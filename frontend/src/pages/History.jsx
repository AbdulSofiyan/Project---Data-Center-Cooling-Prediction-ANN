import { useMemo, useState } from "react";
import { Download, Search, SlidersHorizontal } from "lucide-react";
import PageHeading from "../components/PageHeading";
import { useDashboardData } from "../hooks/useDashboardData";
import { formatDateTime, formatNumber } from "../utils/formatters";

const PAGE_SIZE = 10;

function quoteCsv(value) {
  const text = String(value ?? "");
  return `"${text.replaceAll('"', '""')}"`;
}

export default function History() {
  const { manualPredictions, sensorPredictions, errors, loading } = useDashboardData();
  const [kind, setKind] = useState("all");
  const [query, setQuery] = useState("");
  const [page, setPage] = useState(1);

  const rows = useMemo(() => {
    const manual = manualPredictions.map((record) => ({
      ...record,
      source: "Manual",
      timestamp: record.created_at,
    }));
    const automatic = sensorPredictions.map((record) => ({
      ...record,
      source: "Sensor",
      timestamp: record.timestamp || record.created_at,
    }));
    return [...manual, ...automatic].sort(
      (a, b) => new Date(b.timestamp || 0).getTime() - new Date(a.timestamp || 0).getTime(),
    );
  }, [manualPredictions, sensorPredictions]);

  const filtered = rows.filter((record) => {
    const matchesKind = kind === "all" || record.source.toLowerCase() === kind;
    const searchable = [
      record.source,
      record.model_name,
      record.prediction_horizon,
      record.created_at,
      record.timestamp,
    ].join(" ").toLowerCase();
    return matchesKind && searchable.includes(query.toLowerCase());
  });
  const pageCount = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
  const currentPage = Math.min(page, pageCount);
  const visibleRows = filtered.slice((currentPage - 1) * PAGE_SIZE, currentPage * PAGE_SIZE);
  const partialFailure = errors.manual || errors.sensor;

  function exportCsv() {
    const header = [
      "source",
      "timestamp",
      "inlet_temp",
      "outlet_temp",
      "power_consumption",
      "predicted_temperature",
      "prediction_horizon",
      "model_name",
    ];
    const content = [
      header.map(quoteCsv).join(","),
      ...filtered.map((record) =>
        header.map((key) => quoteCsv(key === "source" ? record.source : record[key])).join(","),
      ),
    ].join("\r\n");
    const url = URL.createObjectURL(new Blob([content], { type: "text/csv;charset=utf-8" }));
    const anchor = document.createElement("a");
    anchor.href = url;
    anchor.download = "cooling-prediction-history.csv";
    anchor.click();
    URL.revokeObjectURL(url);
  }

  return (
    <>
      <PageHeading
        eyebrow="AUDIT TRAIL"
        title="Prediction history"
        description="Manual and automatic records returned by the existing FastAPI history endpoints."
        actions={
          <button type="button" className="button-secondary" onClick={exportCsv} disabled={!filtered.length}>
            <Download size={15} /> Export CSV
          </button>
        }
      />

      {partialFailure && (
        <div className="inline-notice notice-warning" role="status">
          Some history could not be loaded. {errors.manual && `Manual: ${errors.manual} `}{errors.sensor && `Sensor: ${errors.sensor}`}
        </div>
      )}

      <section className="panel history-panel">
        <div className="history-toolbar">
          <div className="history-tabs" role="group" aria-label="Filter records">
            {[
              ["all", "All records"],
              ["sensor", "Sensor"],
              ["manual", "Manual"],
            ].map(([value, label]) => (
              <button
                type="button"
                key={value}
                className={kind === value ? "history-tab history-tab-active" : "history-tab"}
                onClick={() => { setKind(value); setPage(1); }}
              >
                {label}
              </button>
            ))}
          </div>
          <label className="search-field">
            <Search size={16} />
            <input
              type="search"
              value={query}
              onChange={(event) => { setQuery(event.target.value); setPage(1); }}
              placeholder="Search history"
              aria-label="Search prediction history"
            />
          </label>
        </div>

        <div className="table-caption">
          <span><SlidersHorizontal size={14} /> {filtered.length} matching records</span>
          <span>Newest first</span>
        </div>
        <div className="table-scroll">
          <table className="data-table">
            <thead>
              <tr>
                <th>Record</th>
                <th>Timestamp</th>
                <th>Inlet</th>
                <th>Outlet</th>
                <th>Power</th>
                <th>Predicted inlet</th>
                <th>Horizon</th>
                <th>Model</th>
              </tr>
            </thead>
            <tbody>
              {visibleRows.map((record, index) => (
                <tr key={`${record.source}-${record.id ?? record.timestamp}-${index}`}>
                  <td><span className={`source-badge ${record.source === "Sensor" ? "source-sensor" : "source-manual"}`}>{record.source}</span></td>
                  <td className="table-date">{formatDateTime(record.timestamp)}</td>
                  <td>{formatNumber(record.inlet_temp)}</td>
                  <td>{formatNumber(record.outlet_temp)}</td>
                  <td>{formatNumber(record.power_consumption)}</td>
                  <td><strong className="table-forecast">{formatNumber(record.predicted_temperature)} °C</strong></td>
                  <td>{record.prediction_horizon || "—"}</td>
                  <td>{record.model_name || "Not returned"}</td>
                </tr>
              ))}
            </tbody>
          </table>
          {loading && !rows.length && (
            <div className="table-empty"><span className="skeleton table-skeleton" /><span className="skeleton table-skeleton" /></div>
          )}
          {!loading && !visibleRows.length && (
            <div className="table-empty">
              <Search size={20} />
              <strong>{partialFailure ? "History is not available" : "No matching records"}</strong>
              <span>{partialFailure || "A sensor or manual prediction will appear here after it is recorded."}</span>
            </div>
          )}
        </div>
        <div className="table-pagination">
          <span>Page {currentPage} of {pageCount}</span>
          <div>
            <button type="button" className="button-secondary button-small" disabled={currentPage <= 1} onClick={() => setPage(currentPage - 1)}>Previous</button>
            <button type="button" className="button-secondary button-small" disabled={currentPage >= pageCount} onClick={() => setPage(currentPage + 1)}>Next</button>
          </div>
        </div>
      </section>
      <p className="muted-note">Power units are not defined by the API. Manual-history rows do not include model name or prediction horizon; the UI leaves those fields blank rather than inferring them.</p>
    </>
  );
}
