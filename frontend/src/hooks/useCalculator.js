import { useCallback, useEffect, useState } from "react";
import { clearHistory, evaluateExpression, getHealth, getHistory } from "../api/client";

const OPERATORS = ["+", "-", "×", "÷"];

export function useCalculator() {
  const [expression, setExpression] = useState("");
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");
  const [history, setHistory] = useState([]);
  const [online, setOnline] = useState(null);

  const refreshHistory = useCallback(async () => {
    try {
      setHistory((await getHistory()).history);
      setOnline(true);
    } catch {
      setOnline(false);
    }
  }, []);

  useEffect(() => {
    getHealth().then(() => setOnline(true)).catch(() => setOnline(false));
    refreshHistory();
  }, [refreshHistory]);

  const press = (key) => {
    setError("");
    const isOp = OPERATORS.includes(key);
    setExpression((prev) => {
      // After "=", an operator continues from the result; anything else starts fresh.
      const base = result !== null ? (isOp ? String(result) : "") : prev;
      return (base + key).slice(0, 200);
    });
    setResult(null);
  };

  const backspace = () => { setError(""); setResult(null); setExpression((p) => p.slice(0, -1)); };
  const reset = () => { setError(""); setResult(null); setExpression(""); };

  const equals = async () => {
    if (!expression) return;
    try {
      const data = await evaluateExpression(expression);
      setResult(data.result);
      setError("");
      refreshHistory();
    } catch (e) {
      setError(e.message);
    }
  };

  const wipeHistory = async () => { await clearHistory(); setHistory([]); };
  const reuse = (entry) => { setResult(null); setError(""); setExpression(entry.expression); };

  return { expression, result, error, history, online, press, backspace, reset, equals, wipeHistory, reuse };
}
