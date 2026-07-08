import { useState, useMemo } from "react";

const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";

function TabBtn({ active, children, onClick }) {
  return (
    <button onClick={onClick} style={{
      padding: "7px 12px", border: "none", borderRadius: 8, cursor: "pointer",
      background: active ? "#00d4ff18" : "transparent",
      color: active ? CYAN : "#888", fontWeight: active ? 700 : 400, fontSize: 12,
      borderBottom: active ? `2px solid ${CYAN}` : "2px solid transparent"
    }}>{children}</button>
  );
}

function NumBox({ value, onChange, color = "#e0e0e0", w = 46 }) {
  return (
    <input type="number" step="1" value={value}
      onChange={e => onChange(Number(e.target.value) || 0)}
      style={{
        width: w, padding: "4px 4px", textAlign: "center",
        background: "#111827", border: `1px solid ${color}33`,
        borderRadius: 4, color, fontSize: 13, fontFamily: "monospace", outline: "none"
      }}/>
  );
}

function Stat({ label, value, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", justifyContent: "space-between", padding: "4px 0",
      borderBottom: "1px solid #1a1a2e", fontSize: 12 }}>
      <span style={{ color: "#888" }}>{label}</span>
      <span style={{ color, fontWeight: "bold", fontFamily: "monospace" }}>{value}</span>
    </div>
  );
}

// Gaussian elimination with step recording
function gaussianSteps(A_orig, b_orig) {
  const n = A_orig.length;
  const M = A_orig.map((row, i) => [...row, b_orig[i]]);
  const steps = [{ matrix: M.map(r => [...r]), desc: "Initial augmented matrix" }];

  for (let col = 0; col < n; col++) {
    // Partial pivoting
    let maxRow = col;
    for (let r = col + 1; r < n; r++) {
      if (Math.abs(M[r][col]) > Math.abs(M[maxRow][col])) maxRow = r;
    }
    if (maxRow !== col) {
      [M[col], M[maxRow]] = [M[maxRow], M[col]];
      steps.push({ matrix: M.map(r => [...r]), desc: `Swap R${col+1} ↔ R${maxRow+1}` });
    }

    if (Math.abs(M[col][col]) < 1e-10) continue;

    for (let row = col + 1; row < n; row++) {
      if (Math.abs(M[row][col]) < 1e-10) continue;
      const factor = M[row][col] / M[col][col];
      for (let j = 0; j <= n; j++) {
        M[row][j] -= factor * M[col][j];
      }
      steps.push({
        matrix: M.map(r => [...r]),
        desc: `R${row+1} ← R${row+1} − (${factor.toFixed(2)})·R${col+1}`
      });
    }
  }

  // Back substitution
  const solution = new Array(n).fill(null);
  let solvable = true;
  for (let i = n - 1; i >= 0; i--) {
    let pivotCol = -1;
    for (let j = 0; j < n; j++) {
      if (Math.abs(M[i][j]) > 1e-10) { pivotCol = j; break; }
    }
    if (pivotCol === -1) {
      if (Math.abs(M[i][n]) > 1e-10) { solvable = false; break; }
      continue;
    }
    let val = M[i][n];
    for (let j = pivotCol + 1; j < n; j++) {
      if (solution[j] !== null) val -= M[i][j] * solution[j];
    }
    solution[pivotCol] = val / M[i][pivotCol];
  }

  const rank = M.filter(row => row.slice(0, n).some(v => Math.abs(v) > 1e-10)).length;

  return { steps, solution: solvable ? solution : null, rank, solvable };
}

// ─── Step-by-Step Solver ────────────────────────────────
function StepSolver() {
  const [A, setA] = useState([[2, 1, -1], [-3, -1, 2], [-2, 1, 2]]);
  const [b, setB] = useState([8, -11, -3]);
  const [currentStep, setCurrentStep] = useState(0);

  const setEntry = (i, j, val) => {
    const next = A.map(r => [...r]);
    next[i][j] = val;
    setA(next);
    setCurrentStep(0);
  };
  const setB_entry = (i, val) => {
    const next = [...b];
    next[i] = val;
    setB(next);
    setCurrentStep(0);
  };

  const result = useMemo(() => gaussianSteps(A, b), [A, b]);
  const step = result.steps[Math.min(currentStep, result.steps.length - 1)];
  const isLast = currentStep >= result.steps.length - 1;

  const n = A.length;

  return (
    <div>
      {/* Input matrix */}
      <div style={{ fontSize: 11, color: "#888", marginBottom: 4 }}>Edit the system:</div>
      <div style={{ display: "flex", flexDirection: "column", gap: 3, marginBottom: 8 }}>
        {A.map((row, i) => (
          <div key={i} style={{ display: "flex", gap: 3, alignItems: "center" }}>
            {row.map((v, j) => (
              <NumBox key={j} value={v} onChange={val => setEntry(i, j, val)} color={CYAN} w={40}/>
            ))}
            <span style={{ color: "#888", fontSize: 12 }}>=</span>
            <NumBox value={b[i]} onChange={val => setB_entry(i, val)} color={ORANGE} w={40}/>
          </div>
        ))}
      </div>

      {/* Step navigation */}
      <div style={{ display: "flex", gap: 8, alignItems: "center", marginBottom: 8 }}>
        <button onClick={() => setCurrentStep(Math.max(0, currentStep - 1))}
          disabled={currentStep === 0}
          style={{ padding: "4px 12px", background: "#111827", border: "1px solid #333",
            borderRadius: 4, color: currentStep === 0 ? "#555" : CYAN, cursor: "pointer", fontSize: 12 }}>
          ← Prev
        </button>
        <span style={{ flex: 1, textAlign: "center", fontSize: 12, color: GOLD }}>
          Step {currentStep + 1} / {result.steps.length}
        </span>
        <button onClick={() => setCurrentStep(Math.min(result.steps.length - 1, currentStep + 1))}
          disabled={isLast}
          style={{ padding: "4px 12px", background: "#111827", border: "1px solid #333",
            borderRadius: 4, color: isLast ? "#555" : CYAN, cursor: "pointer", fontSize: 12 }}>
          Next →
        </button>
      </div>

      {/* Current step description */}
      <div style={{ padding: 6, background: "#111827", borderRadius: 6, fontSize: 12,
        color: GOLD, textAlign: "center", marginBottom: 8 }}>
        {step.desc}
      </div>

      {/* Matrix display */}
      <div style={{ display: "flex", justifyContent: "center" }}>
        <div style={{ borderLeft: `2px solid #e0e0e0`, borderRight: `2px solid #e0e0e0`,
          padding: "6px 8px", borderRadius: 2 }}>
          {step.matrix.map((row, i) => (
            <div key={i} style={{ display: "flex", gap: 6, fontFamily: "monospace", fontSize: 14 }}>
              {row.map((v, j) => {
                const isAug = j === n;
                const isPivot = j < n && Math.abs(v) > 1e-10 && row.slice(0, j).every(x => Math.abs(x) < 1e-10);
                return (
                  <span key={j} style={{
                    width: 48, textAlign: "right",
                    color: isAug ? ORANGE : isPivot ? GREEN : Math.abs(v) < 1e-10 ? "#555" : "#e0e0e0",
                    fontWeight: isPivot ? "bold" : "normal",
                    borderLeft: isAug ? `2px solid #555` : "none",
                    paddingLeft: isAug ? 6 : 0,
                  }}>
                    {Math.abs(v) < 1e-10 ? "0" : v.toFixed(2)}
                  </span>
                );
              })}
            </div>
          ))}
        </div>
      </div>

      {/* Solution */}
      {isLast && (
        <div style={{ marginTop: 10 }}>
          <Stat label="Rank" value={result.rank.toString()} color={CYAN}/>
          {result.solvable && result.solution ? (
            <>
              <Stat label="Solution type" value="Unique" color={GREEN}/>
              {result.solution.map((v, i) => (
                <Stat key={i} label={`x${i+1}`} value={v !== null ? v.toFixed(4) : "free"} color={GREEN}/>
              ))}
            </>
          ) : !result.solvable ? (
            <Stat label="Solution type" value="No solution (inconsistent)" color={PINK}/>
          ) : (
            <Stat label="Solution type" value="Infinite solutions" color={GOLD}/>
          )}
        </div>
      )}
    </div>
  );
}

// ─── 2D System Visualizer ───────────────────────────────
function System2D() {
  const [a1, setA1] = useState(1);
  const [b1, setB1] = useState(2);
  const [c1, setC1] = useState(5);
  const [a2, setA2] = useState(3);
  const [b2, setB2] = useState(1);
  const [c2, setC2] = useState(5);

  const W = 380, H = 320;
  const cx = W/2, cy = H/2, sc = 40;
  const toScreen = (x, y) => [cx + x*sc, cy - y*sc];

  // Solve
  const det = a1*b2 - b1*a2;
  const hasSolution = Math.abs(det) > 1e-10;
  const sx = hasSolution ? (c1*b2 - b1*c2) / det : null;
  const sy = hasSolution ? (a1*c2 - c1*a2) / det : null;

  // Classification
  const isParallel = Math.abs(det) < 1e-10;
  const isSame = isParallel && Math.abs(a1*c2 - c1*a2) < 1e-10 && Math.abs(b1*c2 - c1*b2) < 1e-10;
  const type = hasSolution ? "Unique" : isSame ? "Infinite" : "None";
  const typeColor = hasSolution ? GREEN : isSame ? GOLD : PINK;

  // Line points
  const xRange = [-5, 5];
  const getY = (a, b, c, x) => Math.abs(b) > 1e-10 ? (c - a*x) / b : null;

  const grid = [];
  for (let i = -4; i <= 4; i++) {
    grid.push(<line key={`v${i}`} x1={cx+i*sc} y1={0} x2={cx+i*sc} y2={H} stroke="#1a1a2e" strokeWidth={0.5}/>);
    grid.push(<line key={`h${i}`} x1={0} y1={cy+i*sc} x2={W} y2={cy+i*sc} stroke="#1a1a2e" strokeWidth={0.5}/>);
  }

  const drawLine = (a, b, c, color) => {
    if (Math.abs(b) > 1e-10) {
      const y1 = getY(a, b, c, xRange[0]);
      const y2 = getY(a, b, c, xRange[1]);
      const [sx1, sy1] = toScreen(xRange[0], y1);
      const [sx2, sy2] = toScreen(xRange[1], y2);
      return <line x1={sx1} y1={sy1} x2={sx2} y2={sy2} stroke={color} strokeWidth={2.5}/>;
    } else if (Math.abs(a) > 1e-10) {
      const x = c / a;
      const [sx1] = toScreen(x, 0);
      return <line x1={sx1} y1={0} x2={sx1} y2={H} stroke={color} strokeWidth={2.5}/>;
    }
    return null;
  };

  return (
    <div>
      <div style={{ fontSize: 11, color: "#888", marginBottom: 4 }}>Edit the equations:</div>
      <div style={{ display: "flex", flexDirection: "column", gap: 4, marginBottom: 8 }}>
        <div style={{ display: "flex", gap: 3, alignItems: "center", fontSize: 12 }}>
          <NumBox value={a1} onChange={setA1} color={CYAN} w={36}/>
          <span style={{color:"#888"}}>x +</span>
          <NumBox value={b1} onChange={setB1} color={CYAN} w={36}/>
          <span style={{color:"#888"}}>y =</span>
          <NumBox value={c1} onChange={setC1} color={CYAN} w={36}/>
        </div>
        <div style={{ display: "flex", gap: 3, alignItems: "center", fontSize: 12 }}>
          <NumBox value={a2} onChange={setA2} color={ORANGE} w={36}/>
          <span style={{color:"#888"}}>x +</span>
          <NumBox value={b2} onChange={setB2} color={ORANGE} w={36}/>
          <span style={{color:"#888"}}>y =</span>
          <NumBox value={c2} onChange={setC2} color={ORANGE} w={36}/>
        </div>
      </div>

      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}>
        {grid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#444" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#444" strokeWidth={1}/>

        {drawLine(a1, b1, c1, CYAN)}
        {drawLine(a2, b2, c2, ORANGE)}

        {hasSolution && sx !== null && (
          <g>
            <circle cx={toScreen(sx, sy)[0]} cy={toScreen(sx, sy)[1]} r={8}
              fill={GREEN} fillOpacity={0.3} stroke={GREEN} strokeWidth={2}/>
            <text x={toScreen(sx, sy)[0]+12} y={toScreen(sx, sy)[1]-8}
              fill={GREEN} fontSize={12} fontWeight="bold">
              ({sx.toFixed(1)}, {sy.toFixed(1)})
            </text>
          </g>
        )}

        <rect x={W-100} y={8} width={90} height={22} rx={11} fill={typeColor} fillOpacity={0.15}/>
        <text x={W-55} y={23} fill={typeColor} fontSize={12} fontWeight="bold" textAnchor="middle">
          {type}
        </text>
      </svg>

      <div style={{ padding: "6px 0" }}>
        <Stat label="det(A)" value={det.toFixed(1)} color={Math.abs(det) > 0.01 ? GREEN : PINK}/>
        <Stat label="Solution type" value={type} color={typeColor}/>
        {hasSolution && <Stat label="Solution" value={`(${sx.toFixed(2)}, ${sy.toFixed(2)})`} color={GREEN}/>}
      </div>
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("gauss");

  return (
    <div style={{
      minHeight: "100vh", background: "#0a0a14", display: "flex",
      alignItems: "center", justifyContent: "center", padding: 16,
      fontFamily: "system-ui, sans-serif"
    }}>
      <div style={{ background: "#0f1117", borderRadius: 16, overflow: "hidden",
        maxWidth: 440, width: "100%" }}>
        <div style={{ padding: "14px 20px 6px", borderBottom: "1px solid #1a1a2e" }}>
          <h2 style={{ margin: 0, color: "#e0e0e0", fontSize: 17, fontWeight: 700 }}>
            Systems Solver
          </h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 8 — Gaussian Elimination</p>
        </div>

        <div style={{ display: "flex", gap: 2, padding: "6px 16px", borderBottom: "1px solid #1a1a2e" }}>
          <TabBtn active={tab === "gauss"} onClick={() => setTab("gauss")}>Step-by-Step</TabBtn>
          <TabBtn active={tab === "graph"} onClick={() => setTab("graph")}>2D Visualizer</TabBtn>
        </div>

        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "gauss" && <StepSolver/>}
          {tab === "graph" && <System2D/>}
        </div>
      </div>
    </div>
  );
}
