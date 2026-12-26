import { useCallback, useEffect, useState } from "react";
import { coolingApi } from "../api/coolingApi";
import { getApiErrorMessage } from "../api/client";

const emptyErrors = {
  health: "",
  manual: "",
  sensor: "",
};

export function useCoolingData() {
  const [health, setHealth] = useState(null);
  const [manualPredictions, setManualPredictions] = useState([]);
  const [sensorPredictions, setSensorPredictions] = useState([]);
  const [errors, setErrors] = useState(emptyErrors);
  const [loading, setLoading] = useState(true);
  const [refreshing, setRefreshing] = useState(false);
  const [lastUpdated, setLastUpdated] = useState(null);

  const refreshAll = useCallback(async () => {
    setRefreshing(true);
    const results = await Promise.allSettled([
      coolingApi.getHealth(),
      coolingApi.getManualPredictions(),
      coolingApi.getSensorPredictions(),
    ]);

    const nextErrors = { ...emptyErrors };
    let receivedResponse = false;

    if (results[0].status === "fulfilled") {
      setHealth(results[0].value);
      receivedResponse = true;
    } else {
      nextErrors.health = getApiErrorMessage(results[0].reason);
    }

    if (results[1].status === "fulfilled") {
      setManualPredictions(results[1].value);
      receivedResponse = true;
    } else {
      nextErrors.manual = getApiErrorMessage(results[1].reason);
    }

    if (results[2].status === "fulfilled") {
      setSensorPredictions(results[2].value.predictions);
      receivedResponse = true;
    } else {
      nextErrors.sensor = getApiErrorMessage(results[2].reason);
    }

    setErrors(nextErrors);
    if (receivedResponse) setLastUpdated(new Date());
    setLoading(false);
    setRefreshing(false);

    return { errors: nextErrors, receivedResponse };
  }, []);

  useEffect(() => {
    refreshAll();
    const intervalId = window.setInterval(refreshAll, 30000);
    return () => window.clearInterval(intervalId);
  }, [refreshAll]);

  return {
    health,
    manualPredictions,
    sensorPredictions,
    errors,
    loading,
    refreshing,
    lastUpdated,
    refreshAll,
  };
}
