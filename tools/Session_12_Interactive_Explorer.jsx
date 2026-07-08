import { useState, useCallback, useRef, useMemo } from "react";

const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";

function TabBtn({ active, children, onClick }) {
  return (
    <button onClick={onClick} style={{
      padding: "7px 11px", border: "none", borderRadius: 8, cursor: "pointer",
      background: active ? "#00d4ff18" : "transparent",
      color: active ? CYAN : "#888", fontWeight: active ? 700 : 400, fontSize: 11,
      borderBottom: active ? `2px solid ${CYAN}` : "2px solid transparent"
    }}>{children}</button>
  );
}

function Stat({ label, value, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", justifyContent: "space-between", padding: "3px 0",
      borderBottom: "1px solid #1a1a2e", fontSize: 12 }}>
      <span style={{ color: "#888" }}>{label}</span>
      <span style={{ color, fontWeight: "bold", fontFamily: "monospace" }}>{value}</span>
    </div>
  );
}

function Slider({ label, value, onChange, min, max, step = 1, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 6, padding: "2px 0" }}>
      <span style={{ color: "#888", fontSize: 11, width: 52 }}>{label}</span>
      <input type="range" min={min} max={max} step={step} value={value}
        onChange={e => onChange(Number(e.target.value))}
        style={{ flex: 1, accentColor: color, height: 3 }}/>
      <span style={{ color, fontSize: 11, fontFamily: "monospace", width: 36, textAlign: "right" }}>
        {value}
      </span>
    </div>
  );
}

// ─── Linear Regression Explorer ─────────────────────────
function RegressionExplorer() {
  const W = 390, H = 300;
  const pad = 40;
  const [points, setPoints] = useState([
    [1, 2], [2, 3.5], [3, 3], [4, 5], [5, 4.5], [6, 6], [7, 7]
  ]);
  const [showResiduals, setShowResiduals] = useState(true);
  const [degree, setDegree] = useState(1);

  // Fit polynomial via normal equation
  const fit = useMemo(() => {
    const n = points.length;
    if (n < 2) return { w: [0, 0], mse: 0, r2: 0 };

    const xs = points.map(p => p[0]);
    const ys = points.map(p => p[1]);

    // Build design matrix
    const A = xs.map(x => Array.from({ length: degree + 1 }, (_, d) => Math.pow(x, d)));

    // A^T A
    const k = degree + 1;
    const ATA = Array(k).fill(null).map(() => Array(k).fill(0));
    const ATy = Array(k).fill(0);
    for (let i = 0; i < k; i++) {
      for (let j = 0; j < k; j++) {
        for (let r = 0; r < n; r++) ATA[i][j] += A[r][i] * A[r][j];
      }
      for (let r = 0; r < n; r++) ATy[i] += A[r][i] * ys[r];
    }

    // Solve (simple for small k)
    try {
      // Gaussian elimination on augmented [ATA | ATy]
      const aug = ATA.map((row, i) => [...row, ATy[i]]);
      for (let col = 0; col < k; col++) {
        let maxR = col;
        for (let r = col + 1; r < k; r++) if (Math.abs(aug[r][col]) > Math.abs(aug[maxR][col])) maxR = r;
        [aug[col], aug[maxR]] = [aug[maxR], aug[col]];
        if (Math.abs(aug[col][col]) < 1e-12) continue;
        for (let r = 0; r < k; r++) {
          if (r === col) continue;
          const f = aug[r][col] / aug[col][col];
          for (let j = 0; j <= k; j++) aug[r][j] -= f * aug[col][j];
        }
      }
      const w = aug.map((row, i) => row[k] / row[i]);

      // Predictions
      const pred = xs.map(x => w.reduce((s, wi, d) => s + wi * Math.pow(x, d), 0));
      const residuals = ys.map((y, i) => y - pred[i]);
      const mse = residuals.reduce((s, r) => s + r * r, 0) / n;
      const yMean = ys.reduce((s, y) => s + y, 0) / n;
      const ssTot = ys.reduce((s, y) => s + (y - yMean) ** 2, 0);
      const ssRes = residuals.reduce((s, r) => s + r * r, 0);
      const r2 = ssTot > 0 ? 1 - ssRes / ssTot : 0;

      return { w, pred, residuals, mse, r2 };
    } catch {
      return { w: [0], mse: 0, r2: 0, pred: [], residuals: [] };
    }
  }, [points, degree]);

  // Scale
  const xMin = 0, xMax = 8, yMin = -1, yMax = 9;
  const toScreen = (x, y) => [
    pad + (x - xMin) / (xMax - xMin) * (W - 2 * pad),
    H - pad - (y - yMin) / (yMax - yMin) * (H - 2 * pad)
  ];
  const fromScreen = (sx, sy) => [
    xMin + (sx - pad) / (W - 2 * pad) * (xMax - xMin),
    yMin + (H - pad - sy) / (H - 2 * pad) * (yMax - yMin)
  ];

  const dragging = useRef(null);
  const handleDown = (i) => (e) => { dragging.current = i; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (dragging.current === null) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const [x, y] = fromScreen(e.clientX - rect.left, e.clientY - rect.top);
    const next = [...points];
    next[dragging.current] = [Math.round(x * 4) / 4, Math.round(y * 4) / 4];
    setPoints(next);
  }, [points]);
  const handleUp = () => { dragging.current = null; };

  // Fit curve for drawing
  const curvePoints = useMemo(() => {
    if (!fit.w) return [];
    const pts = [];
    for (let sx = pad; sx <= W - pad; sx += 2) {
      const [x] = fromScreen(sx, 0);
      const y = fit.w.reduce((s, wi, d) => s + wi * Math.pow(x, d), 0);
      pts.push(toScreen(x, y));
    }
    return pts;
  }, [fit.w, degree]);

  // Grid
  const gridLines = [];
  for (let x = 0; x <= 8; x++) {
    const [sx] = toScreen(x, 0);
    gridLines.push(<line key={`v${x}`} x1={sx} y1={pad} x2={sx} y2={H-pad} stroke="#1a1a2e" strokeWidth={0.5}/>);
  }
  for (let y = 0; y <= 8; y++) {
    const [, sy] = toScreen(0, y);
    gridLines.push(<line key={`h${y}`} x1={pad} y1={sy} x2={W-pad} y2={sy} stroke="#1a1a2e" strokeWidth={0.5}/>);
  }

  const eqStr = degree === 1
    ? `y = ${fit.w?.[0]?.toFixed(2) || 0} + ${fit.w?.[1]?.toFixed(2) || 0}x`
    : `degree ${degree} polynomial`;

  return (
    <div>
      <div style={{ display: "flex", gap: 8, marginBottom: 6 }}>
        {[1, 2, 3].map(d => (
          <button key={d} onClick={() => setDegree(d)} style={{
            padding: "4px 12px", background: degree === d ? "#00d4ff22" : "#111827",
            border: `1px solid ${degree === d ? CYAN : "#333"}`, borderRadius: 5,
            color: degree === d ? CYAN : "#888", fontSize: 11, cursor: "pointer"
          }}>Degree {d}</button>
        ))}
        <label style={{ display: "flex", alignItems: "center", gap: 4, fontSize: 11, color: "#888", marginLeft: "auto" }}>
          <input type="checkbox" checked={showResiduals} onChange={() => setShowResiduals(!showResiduals)}/>
          Residuals
        </label>
      </div>

      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {gridLines}

        {/* Fit curve */}
        {curvePoints.length > 1 && (
          <path d={curvePoints.map((p, i) => `${i === 0 ? "M" : "L"} ${p[0]} ${p[1]}`).join(" ")}
            fill="none" stroke={ORANGE} strokeWidth={2.5}/>
        )}

        {/* Residual lines */}
        {showResiduals && fit.pred && points.map((pt, i) => {
          if (!fit.pred[i]) return null;
          const [sx, sy] = toScreen(pt[0], pt[1]);
          const [, spy] = toScreen(pt[0], fit.pred[i]);
          return <line key={`r${i}`} x1={sx} y1={sy} x2={sx} y2={spy} stroke={PINK} strokeWidth={1.5} strokeDasharray="3,3"/>;
        })}

        {/* Data points */}
        {points.map((pt, i) => {
          const [sx, sy] = toScreen(pt[0], pt[1]);
          return (
            <circle key={i} cx={sx} cy={sy} r={8} fill={CYAN} fillOpacity={0.4}
              stroke={CYAN} strokeWidth={2} style={{ cursor: "grab", touchAction: "none" }}
              onPointerDown={handleDown(i)}/>
          );
        })}
      </svg>

      <Stat label="Equation" value={eqStr} color={ORANGE}/>
      <Stat label="MSE" value={fit.mse?.toFixed(4) || "—"} color={fit.mse < 0.5 ? GREEN : GOLD}/>
      <Stat label="R²" value={fit.r2?.toFixed(4) || "—"} color={fit.r2 > 0.9 ? GREEN : fit.r2 > 0.7 ? GOLD : PINK}/>

      <div style={{ padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888", marginTop: 6 }}>
        Drag points to change the data. The fit updates via the normal equation in real time.
        Pink dashes = residuals (errors the model minimizes).
      </div>
    </div>
  );
}

// ─── FIFA xG Calculator ─────────────────────────────────
function XGCalc() {
  const [distance, setDistance] = useState(15);
  const [angle, setAngle] = useState(30);
  const [isHeader, setIsHeader] = useState(false);

  // Pre-trained coefficients (from the notebook)
  const w = [0.45, -0.012, 0.004, -0.07];
  const xg = Math.max(0, Math.min(1, w[0] + w[1]*distance + w[2]*angle + w[3]*(isHeader?1:0)));

  const barWidth = 340;

  return (
    <div>
      <Slider label="Distance" value={distance} onChange={setDistance} min={3} max={35} color={CYAN}/>
      <Slider label="Angle" value={angle} onChange={setAngle} min={5} max={60} color={ORANGE}/>
      <div style={{ display: "flex", alignItems: "center", gap: 8, padding: "6px 0" }}>
        <span style={{ color: "#888", fontSize: 11, width: 52 }}>Header</span>
        <button onClick={() => setIsHeader(!isHeader)} style={{
          padding: "4px 16px", background: isHeader ? "#ff408133" : "#111827",
          border: `1px solid ${isHeader ? PINK : "#333"}`, borderRadius: 5,
          color: isHeader ? PINK : "#888", fontSize: 11, cursor: "pointer"
        }}>{isHeader ? "Yes" : "No"}</button>
      </div>

      {/* xG bar */}
      <div style={{ marginTop: 8, padding: 10, background: "#111827", borderRadius: 8 }}>
        <div style={{ fontSize: 24, fontWeight: 700, textAlign: "center",
          color: xg > 0.3 ? GREEN : xg > 0.15 ? GOLD : PINK, fontFamily: "monospace" }}>
          xG = {xg.toFixed(3)}
        </div>
        <div style={{ marginTop: 8, height: 12, borderRadius: 6, background: "#1a1a2e", overflow: "hidden" }}>
          <div style={{
            height: "100%", borderRadius: 6, width: `${xg * 100}%`,
            background: `linear-gradient(90deg, ${PINK}, ${GOLD}, ${GREEN})`,
            transition: "width 0.2s"
          }}/>
        </div>
        <div style={{ display: "flex", justifyContent: "space-between", fontSize: 9, color: "#555", marginTop: 2 }}>
          <span>0 (no chance)</span><span>0.5</span><span>1 (certain goal)</span>
        </div>
      </div>

      <div style={{ marginTop: 8 }}>
        <Stat label="Distance" value={`${distance}m`} color={CYAN}/>
        <Stat label="Angle" value={`${angle}°`} color={ORANGE}/>
        <Stat label="Header" value={isHeader ? "Yes" : "No"} color={isHeader ? PINK : GREEN}/>
      </div>

      <div style={{ padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888", marginTop: 6 }}>
        xG = {w[0]} + ({w[1]})×dist + ({w[2]})×angle + ({w[3]})×header
        <br/>= {w[0]} + ({w[1]})×{distance} + ({w[2]})×{angle} + ({w[3]})×{isHeader?1:0}
        <br/>= <span style={{ color: GOLD, fontWeight: "bold" }}>{xg.toFixed(3)}</span>
        <div style={{ marginTop: 6, color: "#666" }}>
          This is the normal equation solution applied to new data — prediction = features × weights.
        </div>
      </div>
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("reg");
  return (
    <div style={{
      minHeight: "100vh", background: "#0a0a14", display: "flex",
      alignItems: "center", justifyContent: "center", padding: 16,
      fontFamily: "system-ui, sans-serif"
    }}>
      <div style={{ background: "#0f1117", borderRadius: 16, overflow: "hidden", maxWidth: 430, width: "100%" }}>
        <div style={{ padding: "14px 20px 6px", borderBottom: "1px solid #1a1a2e" }}>
          <h2 style={{ margin: 0, color: "#e0e0e0", fontSize: 17, fontWeight: 700 }}>Regression Lab</h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 12 — Least Squares & Linear Regression</p>
        </div>
        <div style={{ display: "flex", gap: 2, padding: "6px 16px", borderBottom: "1px solid #1a1a2e" }}>
          <TabBtn active={tab === "reg"} onClick={() => setTab("reg")}>Regression</TabBtn>
          <TabBtn active={tab === "xg"} onClick={() => setTab("xg")}>⚽ xG Calculator</TabBtn>
        </div>
        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "reg" && <RegressionExplorer/>}
          {tab === "xg" && <XGCalc/>}
        </div>
      </div>
    </div>
  );
}
