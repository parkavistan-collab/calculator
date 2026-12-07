const BASE = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

async function request(path, options = {}) {
  let res;
  try {
    res = await fetch(`${BASE}${path}`, {
      headers: { "Content-Type": "application/json" },
      ...options,
    });
  } catch {
    throw new Error("Can't reach the server. Check that the backend is running.");
  }
  const data = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(data.message ?? "Something went wrong");
  return data;
}

export const evaluateExpression = (expression) =>
  request("/api/v1/expression", { method: "POST", body: JSON.stringify({ expression }) });

export const getHistory = () => request("/api/v1/history");
export const clearHistory = () => request("/api/v1/history", { method: "DELETE" });
export const getHealth = () => request("/health");
