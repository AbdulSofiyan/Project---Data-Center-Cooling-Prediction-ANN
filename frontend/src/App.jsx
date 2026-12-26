import { lazy, Suspense, useState } from "react";
import { Navigate, Outlet, Route, Routes } from "react-router-dom";
import Sidebar from "./components/Sidebar";
import Topbar from "./components/Topbar";
import { useCoolingData } from "./hooks/useCoolingData";

const Overview = lazy(() => import("./pages/Overview"));
const Monitoring = lazy(() => import("./pages/Monitoring"));
const Analytics = lazy(() => import("./pages/Analytics"));
const History = lazy(() => import("./pages/History"));
const SystemHealth = lazy(() => import("./pages/SystemHealth"));
const Settings = lazy(() => import("./pages/Settings"));

function DashboardLayout() {
  const data = useCoolingData();
  const [collapsed, setCollapsed] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);

  function toggleNavigation() {
    if (window.matchMedia("(max-width: 760px)").matches) {
      setMobileOpen((open) => !open);
    } else {
      setCollapsed((value) => !value);
    }
  }

  return (
    <div className="app-shell">
      <Sidebar
        collapsed={collapsed}
        mobileOpen={mobileOpen}
        onToggle={toggleNavigation}
        onCloseMobile={() => setMobileOpen(false)}
      />
      <div className={`main-shell ${collapsed ? "main-shell-expanded" : ""}`}>
        <Topbar
          health={data.health}
          healthError={data.errors.health}
          refreshing={data.refreshing}
          lastUpdated={data.lastUpdated}
          onRefresh={data.refreshAll}
        />
        <main className="main-content">
          <Suspense fallback={<div className="route-loading"><span className="button-loader" />Loading view…</div>}>
            <Outlet context={data} />
          </Suspense>
          <footer className="content-footer">
            <span>CoolingOps <span className="footer-dot">/</span> Data Center Cooling Predictor</span>
            <span>History refreshes every 30 seconds · Sensor predictions run on request</span>
          </footer>
        </main>
      </div>
    </div>
  );
}

export default function App() {
  return (
    <Routes>
      <Route element={<DashboardLayout />}>
        <Route index element={<Overview />} />
        <Route path="monitoring" element={<Monitoring />} />
        <Route path="analytics" element={<Analytics />} />
        <Route path="history" element={<History />} />
        <Route path="health" element={<SystemHealth />} />
        <Route path="settings" element={<Settings />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Route>
    </Routes>
  );
}
