import {
  Activity,
  BarChart3,
  ChevronLeft,
  ChevronRight,
  Clock3,
  Gauge,
  HeartPulse,
  Menu,
  Settings,
  Snowflake,
  X,
} from "lucide-react";
import { NavLink } from "react-router-dom";
import { NAV_ITEMS } from "../constants";

const icons = {
  overview: Gauge,
  monitoring: Activity,
  analytics: BarChart3,
  history: Clock3,
  health: HeartPulse,
  settings: Settings,
};

export default function Sidebar({
  collapsed,
  mobileOpen,
  onToggle,
  onCloseMobile,
}) {
  return (
    <>
      {mobileOpen && (
        <button
          type="button"
          className="mobile-backdrop"
          aria-label="Close navigation"
          onClick={onCloseMobile}
        />
      )}
      <aside
        className={`sidebar ${collapsed ? "sidebar-collapsed" : ""} ${
          mobileOpen ? "sidebar-mobile-open" : ""
        }`}
      >
        <div className="brand">
          <div className="brand-mark">
            <Snowflake size={20} strokeWidth={2.2} />
          </div>
          {!collapsed && (
            <div className="brand-copy">
              <span className="brand-title">Cooling<span>Ops</span></span>
              <span className="brand-caption">PREDICTIVE PLATFORM</span>
            </div>
          )}
          <button
            type="button"
            className="icon-button mobile-close"
            aria-label="Close navigation"
            onClick={onCloseMobile}
          >
            <X size={18} />
          </button>
        </div>

        <div className="workspace-label">{!collapsed && "WORKSPACE"}</div>
        <nav className="side-nav" aria-label="Main navigation">
          {NAV_ITEMS.map((item) => {
            const Icon = icons[item.icon];
            return (
              <NavLink
                key={item.path}
                to={item.path}
                end={item.path === "/"}
                title={collapsed ? item.label : undefined}
                className={({ isActive }) =>
                  `nav-link ${isActive ? "nav-link-active" : ""}`
                }
                onClick={onCloseMobile}
              >
                <Icon size={18} strokeWidth={1.9} />
                {!collapsed && <span>{item.label}</span>}
                {!collapsed && item.path === "/" && (
                  <span className="nav-active-mark" />
                )}
              </NavLink>
            );
          })}
        </nav>

        <div className="sidebar-bottom">
          <div className="platform-card">
            <div className="platform-icon"><Activity size={17} /></div>
            {!collapsed && (
              <div>
                <strong>Predictive cooling</strong>
                <span>30 min forecast horizon</span>
              </div>
            )}
          </div>
          <div className="sidebar-footer">
            {!collapsed && <span>DATA CENTER COOLING</span>}
            <button
              type="button"
              className="collapse-button"
              onClick={onToggle}
              aria-label={collapsed ? "Expand sidebar" : "Collapse sidebar"}
              title={collapsed ? "Expand sidebar" : "Collapse sidebar"}
            >
              {collapsed ? <ChevronRight size={17} /> : <ChevronLeft size={17} />}
            </button>
          </div>
        </div>
      </aside>
      <button
        type="button"
        className="mobile-menu-button icon-button"
        aria-label="Open navigation"
        onClick={onToggle}
      >
        <Menu size={19} />
      </button>
    </>
  );
}
