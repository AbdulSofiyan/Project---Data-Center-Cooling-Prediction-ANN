export default function MetricCard({
  title,
  value,
  unit,
  description,
  icon: Icon,
  tone = "cyan",
  loading = false,
  unavailable = false,
}) {
  return (
    <article className={`metric-card metric-${tone}`}>
      <div className="metric-top">
        <div className="metric-icon"><Icon size={18} strokeWidth={1.9} /></div>
        <span className="metric-kicker">{title}</span>
      </div>
      <div className="metric-value-row">
        {loading ? (
          <span className="skeleton metric-skeleton" />
        ) : (
          <>
            <strong>{unavailable ? "—" : value}</strong>
            {unit && !unavailable && <span className="metric-unit">{unit}</span>}
          </>
        )}
      </div>
      <p className="metric-description">{description}</p>
    </article>
  );
}
