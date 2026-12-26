import axios from "axios";

const STORAGE_KEY = "cooling-predictor-api-base-url";
export const DEFAULT_API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

export function normalizeApiBaseUrl(value) {
  let url;
  try {
    url = new URL(value.trim());
  } catch {
    throw new Error("Enter a valid API URL, including http:// or https://.");
  }

  if (!["http:", "https:"].includes(url.protocol)) {
    throw new Error("The API URL must use http:// or https://.");
  }

  return `${url.origin}${url.pathname.replace(/\/+$/, "")}`;
}

export function getApiBaseUrl() {
  const saved = window.localStorage.getItem(STORAGE_KEY);
  return saved ? normalizeApiBaseUrl(saved) : normalizeApiBaseUrl(DEFAULT_API_BASE_URL);
}

export function saveApiBaseUrl(value) {
  const normalized = normalizeApiBaseUrl(value);
  window.localStorage.setItem(STORAGE_KEY, normalized);
  return normalized;
}

export function resetApiBaseUrl() {
  window.localStorage.removeItem(STORAGE_KEY);
  return normalizeApiBaseUrl(DEFAULT_API_BASE_URL);
}

export function getApiErrorMessage(error) {
  const detail = error?.response?.data?.detail;
  if (typeof detail === "string" && detail.trim()) return detail;
  if (Array.isArray(detail)) {
    return detail.map((item) => item.msg || JSON.stringify(item)).join("; ");
  }
  if (typeof error?.response?.data?.message === "string") {
    return error.response.data.message;
  }
  if (error?.code === "ECONNABORTED") {
    return "The API request timed out. Check that the backend is responding.";
  }
  if (error?.request) {
    return "Cannot reach the API. Check the backend status and API URL.";
  }
  return error?.message || "The request could not be completed.";
}

const apiClient = axios.create({
  timeout: 12000,
  headers: { Accept: "application/json" },
});

apiClient.interceptors.request.use((config) => {
  config.baseURL = getApiBaseUrl();
  return config;
});

export default apiClient;
