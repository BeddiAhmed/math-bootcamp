import { useState, useCallback, useRef, useEffect, useMemo } from "react";

const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";

function dot(a, b) { return a[0]*b[0] + a[1]*b[1]; }
function mag(v) { return Math.sqrt(v[0]**2 + v[1]**2); }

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

function Slider({ label, value, onChange, min, max, step = 0.5, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 6, padding: "2px 0" }}>
      <span style={{ color: "#888", fontSize: 11, width: 24, textAlign: "right" }}>{label}</span>
      <input type="range" min={min} max={max} step={step} value={value}
        onChange={e => onChange(Number(e.target.value))}
        style={{ flex: 1, accentColor: color, height: 3 }}/>
      <span style={{ color, fontSize: 11, fontFamily: "monospace", width: 32, textAlign: "right" }}>
        {value.toFixed(1)}
      </span>
    </div>
  );
}

function Arrow({ from, to, color, width = 2.5, label }) {
  const dx = to[0]-from[0], dy = to[1]-from[1];
  const len = Math.sqrt(dx*dx+dy*dy);
  if (len < 2) return null;
  const ux = dx/len, uy = dy/len;
  return (
    <g>
      <line x1={from[0]} y1={from[1]} x2={to[0]-8*ux} y2={to[1]-8*uy}
        stroke={color} strokeWidth={width} strokeLinecap="round"/>
      <polygon points={`${to[0]},${to[1]} ${to[0]-10*ux+4*uy},${to[1]-10*uy-4*ux} ${to[0]-10*ux-4*uy},${to[1]-10*uy+4*ux}`} fill={color}/>
      {label && <text x={to[0]+8} y={to[1]-6} fill={color} fontSize={12} fontWeight="bold" fontFamily="monospace">{label}</text>}
    </g>
  );
}

// Solve 2x2 system: [v1 v2][c1 c2]^T = target
function solve2x2(v1, v2, target) {
  const det = v1[0]*v2[1] - v1[1]*v2[0];
  if (Math.abs(det) < 1e-10) return null; // singular
  const c1 = (target[0]*v2[1] - target[1]*v2[0]) / det;
  const c2 = (v1[0]*target[1] - v1[1]*target[0]) / det;
  return [c1, c2];
}

// ─── Linear Combination Builder ─────────────────────────
function LinCombBuilder() {
  const W = 380, H = 340;
  const cx = W/2, cy = H/2, scale = 35;

  const [v1, setV1] = useState([2, 1]);
  const [v2, setV2] = useState([-1, 2]);
  const [c1, setC1] = useState(1);
  const [c2, setC2] = useState(1);

  const toScreen = (x, y) => [cx + x*scale, cy - y*scale];

  const result = [c1*v1[0] + c2*v2[0], c1*v1[1] + c2*v2[1]];
  const v1s = toScreen(v1[0], v1[1]);
  const v2s = toScreen(v2[0], v2[1]);
  const rs = toScreen(result[0], result[1]);
  const os = toScreen(0, 0);

  // Scaled vectors
  const sv1 = [c1*v1[0], c1*v1[1]];
  const sv2 = [c2*v2[0], c2*v2[1]];
  const sv1s = toScreen(sv1[0], sv1[1]);
  const sv2s = toScreen(sv2[0], sv2[1]);
  // Tip-to-tail: start sv2 from end of sv1
  const sv2_start = sv1s;
  const sv2_end = toScreen(sv1[0]+sv2[0], sv1[1]+sv2[1]);

  // Grid
  const grid = [];
  for (let i = -6; i <= 6; i++) {
    grid.push(<line key={`v${i}`} x1={cx+i*scale} y1={0} x2={cx+i*scale} y2={H} stroke="#1a1a2e" strokeWidth={1}/>);
    grid.push(<line key={`h${i}`} x1={0} y1={cy+i*scale} x2={W} y2={cy+i*scale} stroke="#1a1a2e" strokeWidth={1}/>);
  }

  const dragging = useRef(null);
  const handleDown = (which) => (e) => { dragging.current = which; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const x = Math.round(((e.clientX - rect.left) - cx) / scale * 2) / 2;
    const y = Math.round((cy - (e.clientY - rect.top)) / scale * 2) / 2;
    if (dragging.current === "v1") setV1([x, y]);
    else setV2([x, y]);
  }, []);
  const handleUp = () => { dragging.current = null; };

  // Independence check
  const det = v1[0]*v2[1] - v1[1]*v2[0];
  const independent = Math.abs(det) > 0.01;

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {grid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1.5}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1.5}/>

        {/* Tip-to-tail construction */}
        <Arrow from={os} to={sv1s} color={CYAN} width={1.8}/>
        <Arrow from={sv2_start} to={sv2_end} color={ORANGE} width={1.8}/>

        {/* Result */}
        <Arrow from={os} to={rs} color={GREEN} width={3} label={`(${result[0].toFixed(1)}, ${result[1].toFixed(1)})`}/>

        {/* Original vectors (thin) */}
        <Arrow from={os} to={v1s} color={CYAN} width={1}/>
        <Arrow from={os} to={v2s} color={ORANGE} width={1}/>

        {/* Drag handles */}
        <circle cx={v1s[0]} cy={v1s[1]} r={9} fill={CYAN} fillOpacity={0.25} stroke={CYAN} strokeWidth={2}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("v1")}/>
        <circle cx={v2s[0]} cy={v2s[1]} r={9} fill={ORANGE} fillOpacity={0.25} stroke={ORANGE} strokeWidth={2}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("v2")}/>
      </svg>

      <div style={{ padding: "6px 0" }}>
        <div style={{ color: CYAN, fontSize: 11, fontWeight: 700 }}>c₁ (weight for v₁)</div>
        <Slider label="c₁" value={c1} onChange={setC1} min={-3} max={3} step={0.1} color={CYAN}/>
        <div style={{ color: ORANGE, fontSize: 11, fontWeight: 700, marginTop: 4 }}>c₂ (weight for v₂)</div>
        <Slider label="c₂" value={c2} onChange={setC2} min={-3} max={3} step={0.1} color={ORANGE}/>
      </div>

      <Stat label="v₁" value={`(${v1[0]}, ${v1[1]})`} color={CYAN}/>
      <Stat label="v₂" value={`(${v2[0]}, ${v2[1]})`} color={ORANGE}/>
      <Stat label={`${c1.toFixed(1)}·v₁ + ${c2.toFixed(1)}·v₂`} value={`(${result[0].toFixed(1)}, ${result[1].toFixed(1)})`} color={GREEN}/>
      <Stat label="Independent?" value={independent ? "Yes (det ≠ 0)" : "No (parallel!)"} color={independent ? GREEN : PINK}/>

      <div style={{ marginTop: 6, padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888" }}>
        Drag vector endpoints. Adjust c₁, c₂ to build different linear combinations.
        {!independent && <div style={{ color: PINK, marginTop: 4 }}>Vectors are parallel — span is only a line, not the full plane!</div>}
      </div>
    </div>
  );
}

// ─── Span Visualizer ────────────────────────────────────
function SpanVisualizer() {
  const W = 380, H = 340;
  const cx = W/2, cy = H/2, scale = 30;
  const [v1, setV1] = useState([2, 1]);
  const [v2, setV2] = useState([-1, 2]);

  const toScreen = (x, y) => [cx + x*scale, cy - y*scale];
  const os = toScreen(0, 0);
  const v1s = toScreen(v1[0], v1[1]);
  const v2s = toScreen(v2[0], v2[1]);

  const det = v1[0]*v2[1] - v1[1]*v2[0];
  const independent = Math.abs(det) > 0.01;

  // Generate span samples
  const spanPoints = useMemo(() => {
    const pts = [];
    const seed = v1[0]*100 + v1[1]*10 + v2[0] + v2[1]*0.1;
    for (let i = 0; i < 600; i++) {
      // Deterministic "random" based on index
      const a = Math.sin(i * 12.9898 + seed) * 43758.5453 % 1;
      const b = Math.sin(i * 78.233 + seed * 2) * 43758.5453 % 1;
      const c1 = (a * 2 - 1) * 4;
      const c2 = (b * 2 - 1) * 4;
      const px = c1*v1[0] + c2*v2[0];
      const py = c1*v1[1] + c2*v2[1];
      if (Math.abs(px) < 7 && Math.abs(py) < 7) {
        pts.push(toScreen(px, py));
      }
    }
    return pts;
  }, [v1, v2]);

  const grid = [];
  for (let i = -7; i <= 7; i++) {
    grid.push(<line key={`v${i}`} x1={cx+i*scale} y1={0} x2={cx+i*scale} y2={H} stroke="#1a1a2e" strokeWidth={1}/>);
    grid.push(<line key={`h${i}`} x1={0} y1={cy+i*scale} x2={W} y2={cy+i*scale} stroke="#1a1a2e" strokeWidth={1}/>);
  }

  const dragging = useRef(null);
  const handleDown = (which) => (e) => { dragging.current = which; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const x = Math.round(((e.clientX - rect.left) - cx) / scale * 2) / 2;
    const y = Math.round((cy - (e.clientY - rect.top)) / scale * 2) / 2;
    if (dragging.current === "v1") setV1([x, y]);
    else setV2([x, y]);
  }, []);
  const handleUp = () => { dragging.current = null; };

  const spanDim = independent ? 2 : (mag(v1) < 0.1 && mag(v2) < 0.1 ? 0 : 1);

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {grid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1.5}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1.5}/>

        {/* Span points */}
        {spanPoints.map((pt, i) => (
          <circle key={i} cx={pt[0]} cy={pt[1]} r={2} fill={GOLD} opacity={0.2}/>
        ))}

        {/* Vectors */}
        <Arrow from={os} to={v1s} color={CYAN} width={2.5} label="v₁"/>
        <Arrow from={os} to={v2s} color={ORANGE} width={2.5} label="v₂"/>

        {/* Drag handles */}
        <circle cx={v1s[0]} cy={v1s[1]} r={9} fill={CYAN} fillOpacity={0.25} stroke={CYAN} strokeWidth={2}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("v1")}/>
        <circle cx={v2s[0]} cy={v2s[1]} r={9} fill={ORANGE} fillOpacity={0.25} stroke={ORANGE} strokeWidth={2}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("v2")}/>

        {/* Span dimension badge */}
        <rect x={W-90} y={8} width={80} height={24} rx={12} fill={independent ? GREEN : PINK} fillOpacity={0.15}/>
        <text x={W-50} y={24} fill={independent ? GREEN : PINK} fontSize={12} fontWeight="bold" textAnchor="middle">
          span = {spanDim}D
        </text>
      </svg>

      <Stat label="v₁" value={`(${v1[0]}, ${v1[1]})`} color={CYAN}/>
      <Stat label="v₂" value={`(${v2[0]}, ${v2[1]})`} color={ORANGE}/>
      <Stat label="Span dimension" value={`${spanDim}D${spanDim === 2 ? " (entire R²)" : spanDim === 1 ? " (a line)" : " (origin only)"}`}
        color={independent ? GREEN : PINK}/>
      <Stat label="det(v₁, v₂)" value={det.toFixed(1)} color={Math.abs(det) > 0.01 ? GREEN : PINK}/>

      <div style={{ marginTop: 6, padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888" }}>
        Gold dots = span (all reachable points). Drag vectors to see how span changes.
        Try making them parallel — the span collapses to a line!
      </div>
    </div>
  );
}

// ─── Target Finder ──────────────────────────────────────
function TargetFinder() {
  const W = 380, H = 300;
  const cx = W/2, cy = H/2, scale = 30;
  const [v1] = useState([2, 1]);
  const [v2] = useState([-1, 2]);
  const [tx, setTx] = useState(3);
  const [ty, setTy] = useState(4);

  const toScreen = (x, y) => [cx + x*scale, cy - y*scale];
  const os = toScreen(0, 0);
  const target = [tx, ty];
  const ts = toScreen(tx, ty);

  const coeffs = solve2x2(v1, v2, target);

  const grid = [];
  for (let i = -7; i <= 7; i++) {
    grid.push(<line key={`v${i}`} x1={cx+i*scale} y1={0} x2={cx+i*scale} y2={H} stroke="#1a1a2e" strokeWidth={1}/>);
    grid.push(<line key={`h${i}`} x1={0} y1={cy+i*scale} x2={W} y2={cy+i*scale} stroke="#1a1a2e" strokeWidth={1}/>);
  }

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}>
        {grid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1.5}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1.5}/>

        {/* Scaled vectors tip-to-tail */}
        {coeffs && (() => {
          const sv1 = [coeffs[0]*v1[0], coeffs[0]*v1[1]];
          const sv1s = toScreen(sv1[0], sv1[1]);
          const sv2e = toScreen(sv1[0]+coeffs[1]*v2[0], sv1[1]+coeffs[1]*v2[1]);
          return (
            <g>
              <Arrow from={os} to={sv1s} color={CYAN} width={2}/>
              <Arrow from={sv1s} to={sv2e} color={ORANGE} width={2}/>
            </g>
          );
        })()}

        {/* Original vectors (thin) */}
        <Arrow from={os} to={toScreen(v1[0], v1[1])} color={CYAN} width={1} label="v₁"/>
        <Arrow from={os} to={toScreen(v2[0], v2[1])} color={ORANGE} width={1} label="v₂"/>

        {/* Target */}
        <circle cx={ts[0]} cy={ts[1]} r={7} fill={GREEN} fillOpacity={0.4} stroke={GREEN} strokeWidth={2}/>
        <text x={ts[0]+10} y={ts[1]-6} fill={GREEN} fontSize={12} fontWeight="bold">target</text>
      </svg>

      <div style={{ padding: "6px 0" }}>
        <Slider label="tx" value={tx} onChange={setTx} min={-5} max={5} step={0.5} color={GREEN}/>
        <Slider label="ty" value={ty} onChange={setTy} min={-5} max={5} step={0.5} color={GREEN}/>
      </div>

      <Stat label="Target" value={`(${tx}, ${ty})`} color={GREEN}/>
      {coeffs ? (
        <>
          <Stat label="c₁ (for v₁)" value={coeffs[0].toFixed(2)} color={CYAN}/>
          <Stat label="c₂ (for v₂)" value={coeffs[1].toFixed(2)} color={ORANGE}/>
          <div style={{ marginTop: 6, padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888" }}>
            <span style={{color:GREEN}}>({tx}, {ty})</span> = <span style={{color:CYAN}}>{coeffs[0].toFixed(2)}·v₁</span> + <span style={{color:ORANGE}}>{coeffs[1].toFixed(2)}·v₂</span>
          </div>
        </>
      ) : (
        <div style={{ padding: 8, background: "#ff408118", borderRadius: 6, fontSize: 12, color: PINK, marginTop: 6 }}>
          Vectors are parallel — can't reach arbitrary targets!
        </div>
      )}
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("combo");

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
            Span & Independence Explorer
          </h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 5 — Linear Combinations, Span</p>
        </div>

        <div style={{ display: "flex", gap: 2, padding: "6px 16px",
          borderBottom: "1px solid #1a1a2e", flexWrap: "wrap" }}>
          <TabBtn active={tab === "combo"} onClick={() => setTab("combo")}>Combination</TabBtn>
          <TabBtn active={tab === "span"} onClick={() => setTab("span")}>Span</TabBtn>
          <TabBtn active={tab === "target"} onClick={() => setTab("target")}>Target Finder</TabBtn>
        </div>

        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "combo" && <LinCombBuilder/>}
          {tab === "span" && <SpanVisualizer/>}
          {tab === "target" && <TargetFinder/>}
        </div>
      </div>
    </div>
  );
}
