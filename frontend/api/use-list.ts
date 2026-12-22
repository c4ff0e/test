import { useEffect, useState } from "react";
import { errorMessage } from "./client";

export function useList<T>(load: (signal: AbortSignal) => Promise<T[]>) {
  const [rows, setRows] = useState<T[] | null>(null);
  const [error, setError] = useState("");
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    const controller = new AbortController();
    const { signal } = controller;
    load(signal)
      .then(data => { if (!signal.aborted) setRows(data); })
      .catch(reason => { if (!signal.aborted) setError(errorMessage(reason)); });
    return () => controller.abort();
  }, [load, attempt]);

  function retry() {
    setError("");
    setAttempt(value => value + 1);
  }

  return { rows, setRows, error, retry };
}
