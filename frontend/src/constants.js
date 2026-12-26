export const NAV_ITEMS = [
  { label: "Overview", path: "/", icon: "overview" },
  { label: "Live Monitoring", path: "/monitoring", icon: "monitoring" },
  { label: "Prediction Analytics", path: "/analytics", icon: "analytics" },
  { label: "Prediction History", path: "/history", icon: "history" },
  { label: "System Health", path: "/health", icon: "health" },
  { label: "Settings", path: "/settings", icon: "settings" },
];

export const PREDICTION_GROUPS = [
  {
    title: "Current sensor readings",
    description: "The reading values supplied to the model.",
    fields: [
      { name: "inlet_temp", label: "Inlet temperature", unit: "°C" },
      { name: "outlet_temp", label: "Outlet temperature", unit: "°C" },
      {
        name: "power_consumption",
        label: "Power consumption",
        unit: "",
        hint: "Unit is not specified by the API.",
      },
    ],
  },
  {
    title: "Timestamp features",
    description: "Calendar values associated with the sensor reading.",
    fields: [
      { name: "hour", label: "Hour", min: 0, max: 23, integer: true },
      { name: "day", label: "Day of month", min: 1, max: 31, integer: true },
      { name: "month", label: "Month", min: 1, max: 12, integer: true },
      {
        name: "day_of_week",
        label: "Day of week",
        min: 0,
        max: 6,
        integer: true,
        hint: "API range: 0–6.",
      },
    ],
  },
  {
    title: "Lag features",
    description: "Historical readings at lags 1, 2, 3, and 6.",
    fields: [1, 2, 3, 6].flatMap((lag) => [
      { name: `inlet_temp_lag_${lag}`, label: `Inlet · lag ${lag}`, unit: "°C" },
      { name: `outlet_temp_lag_${lag}`, label: `Outlet · lag ${lag}`, unit: "°C" },
      { name: `power_lag_${lag}`, label: `Power · lag ${lag}` },
    ]),
  },
  {
    title: "Rolling mean features",
    description: "Previous-reading means for windows of 3 and 6.",
    fields: [3, 6].flatMap((window) => [
      {
        name: `inlet_temp_rolling_mean_${window}`,
        label: `Inlet · mean ${window}`,
        unit: "°C",
      },
      {
        name: `outlet_temp_rolling_mean_${window}`,
        label: `Outlet · mean ${window}`,
        unit: "°C",
      },
      { name: `power_rolling_mean_${window}`, label: `Power · mean ${window}` },
    ]),
  },
];

export const PREDICTION_FIELDS = PREDICTION_GROUPS.flatMap((group) => group.fields);
