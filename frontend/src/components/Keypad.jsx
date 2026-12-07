const KEYS = [
  ["C", "(", ")", "÷"],
  ["7", "8", "9", "×"],
  ["4", "5", "6", "-"],
  ["1", "2", "3", "+"],
  ["⌫", "0", ".", "="],
];

const kind = (k) => (k === "=" ? "equals" : "+-×÷".includes(k) ? "op" : "C⌫".includes(k) ? "util" : "num");

export default function Keypad({ onPress, onClear, onBackspace, onEquals }) {
  const handle = (k) => {
    if (k === "C") return onClear();
    if (k === "⌫") return onBackspace();
    if (k === "=") return onEquals();
    onPress(k);
  };

  return (
    <div className="keypad" role="group" aria-label="Calculator keys">
      {KEYS.flat().map((k) => (
        <button key={k} className={`key ${kind(k)}`} onClick={() => handle(k)}
          aria-label={k === "⌫" ? "Backspace" : k === "C" ? "Clear" : k}>
          {k}
        </button>
      ))}
    </div>
  );
}
