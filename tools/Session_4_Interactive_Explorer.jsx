import { useState, useCallback, useRef } from "react";

const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";
const PURPLE = "#b388ff";

function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }

function lpNorm(v, p) {
  if (p === Infinity) return Math.max(...v.map(Math.abs));
  return Math.pow(v.reduce((s, x) => s + Math.pow(Math.abs(x), p), 0), 1 / p);
}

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

function Stat({ label, value, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", justifyContent: "space-between", padding: "4px 0",
      borderBottom: "1px solid #1a1a2e", fontSize: 12 }}>
      <span style={{ color: "#888" }}>{label}</span>
      <span style={{ color, fontWeight: "bold", fontFamily: "monospace" }}>{value}</span>
    </div>
  );
}

function Slider({ label, value, onChange, min, max, step = 1, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 6, padding: "2px 0" }}>
      <span style={{ color: "#888", fontSize: 11, width: 50 }}>{label}</span>
      <input type="range" min={min} max={max} step={step} value={value}
        onChange={e => onChange(Number(e.target.value))}
        style={{ flex: 1, accentColor: color, height: 3 }}/>
      <span style={{ color, fontSize: 11, fontFamily: "monospace", width: 36, textAlign: "right" }}>
        {typeof value === "number" ? (Number.isInteger(step) ? value : value.toFixed(1)) : value}
      </span>
    </div>
  );
}

// ─── Unit Ball Explorer ─────────────────────────────────
function UnitBallExplorer() {
  const [p, setP] = useState(2);
  const W = 360, H = 360;
  const cx = W/2, cy = H/2, scale = 130;

  const toScreen = (x, y) => [cx + x * scale, cy - y * scale];

  // Generate unit ball boundary
  const points = [];
  const N = 500;
  for (let i = 0; i <= N; i++) {
    const theta = (i / N) * 2 * Math.PI;
    const rawX = Math.cos(theta);
    const rawY = Math.sin(theta);
    const norm = lpNorm([rawX, rawY], p);
    if (norm > 0) {
      const x = rawX / norm;
      const y = rawY / norm;
      points.push(toScreen(x, y));
    }
  }

  const pathD = points.map((pt, i) => `${i === 0 ? "M" : "L"} ${pt[0]} ${pt[1]}`).join(" ") + " Z";

  const pLabel = p >= 20 ? "∞" : p.toString();
  const color = p === 1 ? CYAN : p === 2 ? ORANGE : p >= 20 ? GREEN : PURPLE;
  const shapeName = p === 1 ? "Diamond" : p === 2 ? "Circle" : p >= 20 ? "Square" : `p=${p}`;

  // Grid
  const grid = [];
  for (let i = -1; i <= 1; i++) {
    const [sx, sy] = toScreen(i, -1.2);
    const [ex, ey] = toScreen(i, 1.2);
    grid.push(<line key={`v${i}`} x1={sx} y1={sy} x2={ex} y2={ey} stroke="#1a1a2e" strokeWidth={1}/>);
    const [sx2, sy2] = toScreen(-1.2, i);
    const [ex2, ey2] = toScreen(1.2, i);
    grid.push(<line key={`h${i}`} x1={sx2} y1={sy2} x2={ex2} y2={ey2} stroke="#1a1a2e" strokeWidth={1}/>);
  }

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}>
        {grid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1}/>
        <path d={pathD} fill={color} fillOpacity={0.12} stroke={color} strokeWidth={2.5}/>
        <text x={cx} y={28} fill={color} fontSize={16} fontWeight="bold" textAnchor="middle">
          L{pLabel} Unit Ball — {shapeName}
        </text>
        <text x={cx} y={H - 12} fill="#555" fontSize={11} textAnchor="middle">
          All points where ||v||_{pLabel} ≤ 1
        </text>
      </svg>
      <Slider label={`p = ${p >= 20 ? "∞" : p}`} value={p} onChange={setP} min={0.3} max={20} step={0.1} color={color}/>
      <div style={{ padding: "6px 0", fontSize: 11, color: "#888", lineHeight: 1.6 }}>
        {p < 1 && <span style={{color: PINK}}>p &lt; 1: Not a true norm (violates triangle inequality). Notice the concave "star" shape.</span>}
        {p === 1 && <span style={{color: CYAN}}>L1 (Manhattan): Diamond shape. Corners on axes promote <strong style={{color:CYAN}}>sparsity</strong> in regularization.</span>}
        {p > 1 && p < 2 && <span>Between L1 and L2. Shape transitions from diamond to circle.</span>}
        {p === 2 && <span style={{color: ORANGE}}>L2 (Euclidean): Perfect circle. Smooth, rotationally invariant. Default for most applications.</span>}
        {p > 2 && p < 20 && <span>Between L2 and L∞. Shape transitions from circle toward square.</span>}
        {p >= 20 && <span style={{color: GREEN}}>L∞ (Chebyshev): Square. Only the largest component matters.</span>}
      </div>
    </div>
  );
}

// ─── Norm Calculator ────────────────────────────────────
function NormCalculator() {
  const [v, setV] = useState([3, -4, 1]);

  const setComp = (idx, val) => {
    const next = [...v];
    next[idx] = val;
    setV(next);
  };

  const l1 = lpNorm(v, 1);
  const l2 = lpNorm(v, 2);
  const linf = lpNorm(v, Infinity);

  return (
    <div>
      <div style={{ color: "#e0e0e0", fontSize: 13, fontWeight: 600, marginBottom: 6 }}>
        v = ({v.join(", ")})
      </div>
      {["x", "y", "z"].map((c, i) => (
        <Slider key={i} label={c} value={v[i]} onChange={val => setComp(i, val)}
          min={-10} max={10} step={0.5} color={CYAN}/>
      ))}

      <div style={{ marginTop: 10 }}>
        <Stat label="L1 (Manhattan)" value={l1.toFixed(2)} color={CYAN}/>
        <Stat label="L2 (Euclidean)" value={l2.toFixed(2)} color={ORANGE}/>
        <Stat label="L∞ (Chebyshev)" value={linf.toFixed(2)} color={GREEN}/>
      </div>

      <div style={{ marginTop: 8, display: "flex", gap: 6 }}>
        {[
          { label: "L1", val: l1, color: CYAN, max: 30 },
          { label: "L2", val: l2, color: ORANGE, max: 30 },
          { label: "L∞", val: linf, color: GREEN, max: 30 },
        ].map(({ label, val, color, max }) => (
          <div key={label} style={{ flex: 1 }}>
            <div style={{ fontSize: 10, color, textAlign: "center", marginBottom: 2 }}>{label}</div>
            <div style={{ height: 80, background: "#1a1a2e", borderRadius: 4, position: "relative", overflow: "hidden" }}>
              <div style={{
                position: "absolute", bottom: 0, width: "100%",
                height: `${Math.min((val / max) * 100, 100)}%`,
                background: color, opacity: 0.3, borderRadius: "0 0 4px 4px",
                transition: "height 0.15s"
              }}/>
              <div style={{
                position: "absolute", bottom: 4, width: "100%",
                textAlign: "center", fontSize: 13, fontWeight: "bold", color
              }}>{val.toFixed(1)}</div>
            </div>
          </div>
        ))}
      </div>

      <div style={{ marginTop: 8, padding: 8, background: "#111827", borderRadius: 6,
        fontSize: 11, color: "#888", lineHeight: 1.6 }}>
        <div><span style={{color:CYAN}}>L1</span>: |{v.map(x => Math.abs(x).toFixed(1)).join("| + |")}| = <strong style={{color:CYAN}}>{l1.toFixed(1)}</strong></div>
        <div><span style={{color:ORANGE}}>L2</span>: √({v.map(x => (x*x).toFixed(1)).join(" + ")}) = <strong style={{color:ORANGE}}>{l2.toFixed(2)}</strong></div>
        <div><span style={{color:GREEN}}>L∞</span>: max({v.map(x => Math.abs(x).toFixed(1)).join(", ")}) = <strong style={{color:GREEN}}>{linf.toFixed(1)}</strong></div>
        <div style={{ marginTop: 4, color: "#666" }}>Always: L∞ ≤ L2 ≤ L1 ✓</div>
      </div>
    </div>
  );
}

// ─── Regularization Simulator ───────────────────────────
function RegSim() {
  const [lambda, setLambda] = useState(0.3);
  const [step, setStep] = useState(0);

  const initWeights = [0.8, 0.3, 0.25, 0.15, 0.1, -0.05, 0.02, -0.01];
  const labels = ["feat_1", "feat_2", "feat_3", "feat_4", "feat_5", "noise_1", "noise_2", "noise_3"];

  // Simulate L1 and L2 over `step` iterations
  let wL1 = [...initWeights];
  let wL2 = [...initWeights];
  const lr = 0.1;
  for (let s = 0; s < step; s++) {
    wL1 = wL1.map(w => Math.sign(w) * Math.max(Math.abs(w) - lr * lambda, 0));
    wL2 = wL2.map(w => w * (1 - lr * lambda));
  }

  const nzL1 = wL1.filter(w => Math.abs(w) > 1e-6).length;
  const nzL2 = wL2.filter(w => Math.abs(w) > 1e-6).length;

  const barW = 340;
  const maxW = 1;

  return (
    <div>
      <Slider label="λ" value={lambda} onChange={setLambda} min={0} max={1} step={0.05} color={GOLD}/>
      <Slider label="Steps" value={step} onChange={setStep} min={0} max={50} step={1} color={GOLD}/>

      <div style={{ marginTop: 8, fontSize: 11, color: CYAN, fontWeight: 700 }}>L1 Regularization (Lasso) — {nzL1}/8 nonzero</div>
      {wL1.map((w, i) => (
        <div key={`l1${i}`} style={{ display: "flex", alignItems: "center", gap: 4, padding: "1px 0" }}>
          <span style={{ width: 52, fontSize: 10, color: i >= 5 ? PINK : "#888", textAlign: "right" }}>{labels[i]}</span>
          <div style={{ flex: 1, height: 12, background: "#1a1a2e", borderRadius: 3, position: "relative" }}>
            <div style={{
              position: "absolute", left: barW / 2, top: 0, height: "100%",
              width: `${Math.abs(w) / maxW * 50}%`,
              transform: w < 0 ? "translateX(-100%)" : "none",
              background: Math.abs(w) < 1e-6 ? "#333" : CYAN,
              opacity: Math.abs(w) < 1e-6 ? 0.3 : 0.6,
              borderRadius: 3, transition: "width 0.15s"
            }}/>
          </div>
          <span style={{ width: 40, fontSize: 10, fontFamily: "monospace", color: Math.abs(w) < 1e-6 ? "#555" : CYAN }}>
            {Math.abs(w) < 1e-6 ? "0" : w.toFixed(3)}
          </span>
        </div>
      ))}

      <div style={{ marginTop: 10, fontSize: 11, color: ORANGE, fontWeight: 700 }}>L2 Regularization (Ridge) — {nzL2}/8 nonzero</div>
      {wL2.map((w, i) => (
        <div key={`l2${i}`} style={{ display: "flex", alignItems: "center", gap: 4, padding: "1px 0" }}>
          <span style={{ width: 52, fontSize: 10, color: i >= 5 ? PINK : "#888", textAlign: "right" }}>{labels[i]}</span>
          <div style={{ flex: 1, height: 12, background: "#1a1a2e", borderRadius: 3, position: "relative" }}>
            <div style={{
              position: "absolute", left: barW / 2, top: 0, height: "100%",
              width: `${Math.abs(w) / maxW * 50}%`,
              transform: w < 0 ? "translateX(-100%)" : "none",
              background: Math.abs(w) < 1e-6 ? "#333" : ORANGE,
              opacity: Math.abs(w) < 1e-6 ? 0.3 : 0.6,
              borderRadius: 3, transition: "width 0.15s"
            }}/>
          </div>
          <span style={{ width: 40, fontSize: 10, fontFamily: "monospace", color: Math.abs(w) < 1e-6 ? "#555" : ORANGE }}>
            {Math.abs(w) < 1e-6 ? "~0" : w.toFixed(3)}
          </span>
        </div>
      ))}

      <div style={{ marginTop: 10, padding: 8, background: "#111827", borderRadius: 6,
        fontSize: 11, color: "#888", lineHeight: 1.7 }}>
        <span style={{color:CYAN}}>L1</span> drives small weights to <strong style={{color:CYAN}}>exactly zero</strong> (noise features vanish).
        <br/>
        <span style={{color:ORANGE}}>L2</span> shrinks all weights but they <strong style={{color:ORANGE}}>never reach zero</strong>.
        <br/>
        <span style={{color:PINK}}>Pink labels</span> = noise features. Watch L1 eliminate them as steps increase.
      </div>
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("ball");

  return (
    <div style={{
      minHeight: "100vh", background: "#0a0a14", display: "flex",
      alignItems: "center", justifyContent: "center", padding: 16,
      fontFamily: "system-ui, sans-serif"
    }}>
      <div style={{ background: "#0f1117", borderRadius: 16, overflow: "hidden",
        maxWidth: 420, width: "100%" }}>
        <div style={{ padding: "14px 20px 6px", borderBottom: "1px solid #1a1a2e" }}>
          <h2 style={{ margin: 0, color: "#e0e0e0", fontSize: 17, fontWeight: 700 }}>
            Norm Explorer
          </h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 4 — Norms, Distance, Regularization</p>
        </div>

        <div style={{ display: "flex", gap: 2, padding: "6px 16px",
          borderBottom: "1px solid #1a1a2e", flexWrap: "wrap" }}>
          <TabBtn active={tab === "ball"} onClick={() => setTab("ball")}>Unit Ball</TabBtn>
          <TabBtn active={tab === "calc"} onClick={() => setTab("calc")}>Calculator</TabBtn>
          <TabBtn active={tab === "reg"} onClick={() => setTab("reg")}>Regularization</TabBtn>
        </div>

        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "ball" && <UnitBallExplorer/>}
          {tab === "calc" && <NormCalculator/>}
          {tab === "reg" && <RegSim/>}
        </div>
      </div>
    </div>
  );
}
