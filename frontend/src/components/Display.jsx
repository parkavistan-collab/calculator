export default function Display({ expression, result, error }) {
  return (
    <div className="display" aria-live="polite">
      <div className="expr">{expression || "0"}</div>
      <div className={`out ${error ? "err" : ""}`}>{error ? error : result !== null ? `= ${result}` : "\u00A0"}</div>
    </div>
  );
}
