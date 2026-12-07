export default function Tape({ history, onReuse, onClear }) {
  return (
    <aside className="tape" aria-label="Calculation history">
      <header>
        <h2>Paper tape</h2>
        {history.length > 0 && <button className="link" onClick={onClear}>Clear tape</button>}
      </header>
      {history.length === 0 ? (
        <p className="empty">Nothing here yet. Press = and your calculations print on this tape.</p>
      ) : (
        <ol>
          {history.map((h, i) => (
            <li key={h.timestamp + i}>
              <button onClick={() => onReuse(h)} title="Use this expression again">
                <span className="e">{h.expression}</span>
                <span className="r">{h.result}</span>
              </button>
            </li>
          ))}
        </ol>
      )}
    </aside>
  );
}
