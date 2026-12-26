import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";
import { formatShortTime } from "../utils/formatters";

function ChartTooltip({ active, payload, label }) {
  if (!active || !payload?.length) return null;
  return (
    <div className="chart-tooltip">
      <strong>{formatShortTime(label)}</strong>
      {payload.map((item) => (
        <div className="tooltip-line" key={item.dataKey}>
          <span className="tooltip-dot" style={{ background: item.color }} />
          <span>{item.name}</span>
          <b>{Number(item.value).toFixed(2)} °C</b>
        </div>
      ))}
    </div>
  );
}

export default function TemperatureChart({ data, compact = false }) {
  if (!data.length) {
    return (
      <div className="chart-empty">
        <span className="empty-chart-icon">⌁</span>
        <strong>No sensor prediction history yet</strong>
        <span>Run a sensor prediction to populate this chart with API data.</span>
      </div>
    );
  }

  return (
    <div className={`chart-wrap ${compact ? "chart-compact" : ""}`}>
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={data} margin={{ top: 10, right: 12, left: -12, bottom: 0 }}>
          <CartesianGrid stroke="#202b3d" strokeDasharray="3 5" vertical={false} />
          <XAxis
            dataKey="timestamp"
            tickFormatter={formatShortTime}
            tick={{ fill: "#8290a4", fontSize: 11 }}
            axisLine={{ stroke: "#283449" }}
            tickLine={false}
            minTickGap={30}
          />
          <YAxis
            tick={{ fill: "#8290a4", fontSize: 11 }}
            axisLine={false}
            tickLine={false}
            tickFormatter={(value) => `${value}°`}
            width={44}
            domain={["auto", "auto"]}
          />
          <Tooltip content={<ChartTooltip />} />
          <Legend
            verticalAlign="top"
            align="right"
            iconType="circle"
            iconSize={7}
            wrapperStyle={{ color: "#a8b3c4", fontSize: 11, paddingBottom: 16 }}
          />
          <Line
            name="Recorded inlet"
            type="monotone"
            dataKey="inlet_temp"
            stroke="#32d5c2"
            strokeWidth={2.3}
            dot={false}
            activeDot={{ r: 4, strokeWidth: 0 }}
            connectNulls
          />
          <Line
            name="30 min forecast"
            type="monotone"
            dataKey="predicted_temperature"
            stroke="#8c7bff"
            strokeWidth={2.1}
            strokeDasharray="5 4"
            dot={false}
            activeDot={{ r: 4, strokeWidth: 0 }}
            connectNulls
          />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}
