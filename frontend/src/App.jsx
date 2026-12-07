import { useEffect } from "react";
import Display from "./components/Display";
import Keypad from "./components/Keypad";
import Tape from "./components/Tape";
import { useCalculator } from "./hooks/useCalculator";

export default function App() {
  const c = useCalculator();

  useEffect(() => {
    const onKey = (e) => {
      if (/^[0-9.()+\-]$/.test(e.key)) c.press(e.key);
      else if (e.key === "*") c.press("×");
      else if (e.key === "/") { e.preventDefault(); c.press("÷"); }
      else if (e.key === "Enter" || e.key === "=") { e.preventDefault(); c.equals(); }
      else if (e.key === "Backspace") c.backspace();
      else if (e.key === "Escape") c.reset();
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  });

  return (
    <main className="app">
      <section className="machine">
        <div className="top">
          <h1>Tape</h1>
          <span className={`status ${c.online === false ? "down" : "up"}`}>
            {c.online === null ? "Connecting…" : c.online ? "API connected" : "API offline"}
          </span>
        </div>
        <Display expression={c.expression} result={c.result} error={c.error} />
        <Keypad onPress={c.press} onClear={c.reset} onBackspace={c.backspace} onEquals={c.equals} />
      </section>
      <Tape history={c.history} onReuse={c.reuse} onClear={c.wipeHistory} />
    </main>
  );
}
