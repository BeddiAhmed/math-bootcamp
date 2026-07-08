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
    <div style={{ display: "flex", justifyContent: "space-between", padding: "4px 0",
      borderBottom: "1px solid #1a1a2e", fontSize: 12 }}>
      <span style={{ color: "#888" }}>{label}</span>
      <span style={{ color, fontWeight: "bold", fontFamily: "monospace" }}>{value}</span>
    </div>
  );
}

// ─── Determinant Visualizer ─────────────────────────────
function DetViz() {
  const W = 390, H = 340;
  const cx = W/2, cy = H/2, sc = 40;
  const [c1, setC1] = useState([3, 1]);
  const [c2, setC2] = useState([1, 2]);

  const toScreen = (x, y) => [cx + x*sc, cy - y*sc];
  const os = toScreen(0, 0);
  const c1s = toScreen(c1[0], c1[1]);
  const c2s = toScreen(c2[0], c2[1]);
  const sums = toScreen(c1[0]+c2[0], c1[1]+c2[1]);

  const det = c1[0]*c2[1] - c1[1]*c2[0];
  const absDet = Math.abs(det);
  const invertible = absDet > 0.01;
  const signColor = det > 0.01 ? GREEN : det < -0.01 ? ORANGE : PINK;

  const dragging = useRef(null);
  const handleDown = (w) => (e) => { dragging.current = w; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const x = Math.round(((e.clientX - rect.left) - cx) / sc * 4) / 4;
    const y = Math.round((cy - (e.clientY - rect.top)) / sc * 4) / 4;
    if (dragging.current === "c1") setC1([x, y]);
    else setC2([x, y]);
  }, []);
  const handleUp = () => { dragging.current = null; };

  const sgrid = [];
  for (let i = -4; i <= 4; i++) {
    sgrid.push(<line key={`v${i}`} x1={cx+i*sc} y1={0} x2={cx+i*sc} y2={H} stroke="#1a1a2e" strokeWidth={0.5}/>);
    sgrid.push(<line key={`h${i}`} x1={0} y1={cy+i*sc} x2={W} y2={cy+i*sc} stroke="#1a1a2e" strokeWidth={0.5}/>);
  }

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {sgrid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1}/>

        {/* Parallelogram */}
        <polygon points={`${os[0]},${os[1]} ${c1s[0]},${c1s[1]} ${sums[0]},${sums[1]} ${c2s[0]},${c2s[1]}`}
          fill={signColor} fillOpacity={0.15} stroke={signColor} strokeWidth={2}/>

        {/* Area label */}
        {absDet > 0.01 && (
          <text x={(os[0]+c1s[0]+sums[0]+c2s[0])/4} y={(os[1]+c1s[1]+sums[1]+c2s[1])/4+5}
            fill={signColor} fontSize={16} fontWeight="bold" textAnchor="middle">
            Area = {absDet.toFixed(1)}
          </text>
        )}

        {/* Column vectors */}
        {[["c1", c1s, CYAN, `col₁(${c1[0]},${c1[1]})`], ["c2", c2s, ORANGE, `col₂(${c2[0]},${c2[1]})`]].map(([w, pos, col, lbl]) => (
          <g key={w}>
            <line x1={os[0]} y1={os[1]} x2={pos[0]} y2={pos[1]} stroke={col} strokeWidth={2.5} strokeLinecap="round"/>
            <circle cx={pos[0]} cy={pos[1]} r={5} fill={col}/>
            <text x={pos[0]+8} y={pos[1]-6} fill={col} fontSize={11} fontWeight="bold">{lbl}</text>
            <circle cx={pos[0]} cy={pos[1]} r={12} fill={col} fillOpacity={0.15} stroke={col} strokeWidth={1.5}
              style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown(w)}/>
          </g>
        ))}
      </svg>

      <div style={{ padding: "6px 0" }}>
        <Stat label="det(A) = ad − bc" value={`(${c1[0]})(${c2[1]}) − (${c1[1]})(${c2[0]}) = ${det.toFixed(1)}`} color={signColor}/>
        <Stat label="Parallelogram area" value={`|${det.toFixed(1)}| = ${absDet.toFixed(1)}`} color={GOLD}/>
        <Stat label="Invertible?" value={invertible ? "Yes (det ≠ 0)" : "No (det = 0, SINGULAR)"} color={invertible ? GREEN : PINK}/>
        <Stat label="Orientation" value={det > 0.01 ? "Preserved (CCW)" : det < -0.01 ? "Flipped (CW)" : "Collapsed"} color={signColor}/>
      </div>

      {invertible && (
        <div style={{ padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888", marginTop: 4 }}>
          <div style={{ marginBottom: 4, color: "#e0e0e0", fontWeight: 600 }}>A⁻¹ =</div>
          <div style={{ fontFamily: "monospace" }}>
            1/{det.toFixed(1)} × [[ {c2[1].toFixed(1)}, {(-c2[0]).toFixed(1)} ], [ {(-c1[1]).toFixed(1)}, {c1[0].toFixed(1)} ]]
          </div>
          <div style={{ marginTop: 2 }}>
            = [[ {(c2[1]/det).toFixed(3)}, {(-c2[0]/det).toFixed(3)} ], [ {(-c1[1]/det).toFixed(3)}, {(c1[0]/det).toFixed(3)} ]]
          </div>
        </div>
      )}
      {!invertible && (
        <div style={{ padding: 8, background: "#ff408118", borderRadius: 6, fontSize: 11, color: PINK, marginTop: 4 }}>
          Columns are parallel → parallelogram collapses to a line → no inverse exists!
        </div>
      )}
    </div>
  );
}

// ─── FIFA Triangle ──────────────────────────────────────
function FIFATriangle() {
  const W = 390, H = 350;
  const [p1, setP1] = useState([25, 20]);
  const [p2, setP2] = useState([22, 34]);
  const [p3, setP3] = useState([25, 48]);

  // Scale: 1 unit = ~3px, pitch portion shown
  const ox = 10, oy = 5;
  const sc = 5;
  const toScreen = (x, y) => [ox + x*sc, H - oy - y*sc];

  const pts = [p1, p2, p3];
  const screenPts = pts.map(p => toScreen(p[0], p[1]));

  // Determinant-based area
  const M = [[p2[0]-p1[0], p3[0]-p1[0]], [p2[1]-p1[1], p3[1]-p1[1]]];
  const det = M[0][0]*M[1][1] - M[0][1]*M[1][0];
  const area = Math.abs(det) / 2;
  const quality = area > 80 ? "EXCELLENT" : area > 40 ? "GOOD" : area > 15 ? "TIGHT" : "DANGER!";
  const qColor = area > 80 ? GREEN : area > 40 ? CYAN : area > 15 ? GOLD : PINK;

  const dragging = useRef(null);
  const handleDown = (i) => (e) => { dragging.current = i; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (dragging.current === null) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const x = Math.round(((e.clientX - rect.left) - ox) / sc);
    const y = Math.round((H - oy - (e.clientY - rect.top)) / sc);
    const setter = [setP1, setP2, setP3][dragging.current];
    setter([Math.max(5, Math.min(50, x)), Math.max(5, Math.min(63, y))]);
  }, []);
  const handleUp = () => { dragging.current = null; };

  // Pitch lines (simplified)
  const pitchLines = [];
  const psc = (x, y) => toScreen(x, y);
  // boundary
  pitchLines.push(<rect key="p" x={psc(0,0)[0]} y={psc(0,68)[1]} width={105*sc} height={68*sc}
    fill="none" stroke="#2a5e2a" strokeWidth={1.5}/>);
  // center
  pitchLines.push(<line key="cl" x1={psc(52.5,0)[0]} y1={psc(52.5,0)[1]} x2={psc(52.5,68)[0]} y2={psc(52.5,68)[1]} stroke="#2a5e2a" strokeWidth={1}/>);

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {pitchLines}

        {/* Triangle */}
        <polygon points={screenPts.map(p => p.join(",")).join(" ")}
          fill={qColor} fillOpacity={0.15} stroke={qColor} strokeWidth={2}/>

        {/* Area label */}
        <text x={(screenPts[0][0]+screenPts[1][0]+screenPts[2][0])/3}
              y={(screenPts[0][1]+screenPts[1][1]+screenPts[2][1])/3+5}
          fill={qColor} fontSize={14} fontWeight="bold" textAnchor="middle">
          {area.toFixed(0)} m²
        </text>

        {/* Players */}
        {screenPts.map((sp, i) => (
          <g key={i}>
            <circle cx={sp[0]} cy={sp[1]} r={10} fill="white" fillOpacity={0.15}
              stroke="white" strokeWidth={2} style={{ cursor: "grab", touchAction: "none" }}
              onPointerDown={handleDown(i)}/>
            <text x={sp[0]} y={sp[1]+4} fill="white" fontSize={10} fontWeight="bold" textAnchor="middle">
              {["CB1", "CB2", "CB3"][i]}
            </text>
          </g>
        ))}

        <text x={W/2} y={20} fill={qColor} fontSize={14} fontWeight="bold" textAnchor="middle">
          {quality}
        </text>
      </svg>

      <Stat label="CB1" value={`(${p1[0]}, ${p1[1]})`}/>
      <Stat label="CB2" value={`(${p2[0]}, ${p2[1]})`}/>
      <Stat label="CB3" value={`(${p3[0]}, ${p3[1]})`}/>
      <Stat label="det(shape matrix)" value={det.toFixed(1)} color={Math.abs(det) > 1 ? GREEN : PINK}/>
      <Stat label="Triangle area" value={`${area.toFixed(1)} m²`} color={qColor}/>
      <Stat label="Shape quality" value={quality} color={qColor}/>

      <div style={{ padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888", marginTop: 6 }}>
        Drag defenders on the pitch. Area = ½|det| of the displacement matrix.
        If all three are in a line (det ≈ 0), attackers can split them easily!
      </div>
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("det");

  return (
    <div style={{
      minHeight: "100vh", background: "#0a0a14", display: "flex",
      alignItems: "center", justifyContent: "center", padding: 16,
      fontFamily: "system-ui, sans-serif"
    }}>
      <div style={{ background: "#0f1117", borderRadius: 16, overflow: "hidden", maxWidth: 430, width: "100%" }}>
        <div style={{ padding: "14px 20px 6px", borderBottom: "1px solid #1a1a2e" }}>
          <h2 style={{ margin: 0, color: "#e0e0e0", fontSize: 17, fontWeight: 700 }}>Determinant Explorer</h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 11 — Determinants & Invertibility</p>
        </div>
        <div style={{ display: "flex", gap: 2, padding: "6px 16px", borderBottom: "1px solid #1a1a2e" }}>
          <TabBtn active={tab === "det"} onClick={() => setTab("det")}>Parallelogram</TabBtn>
          <TabBtn active={tab === "fifa"} onClick={() => setTab("fifa")}>⚽ Defense</TabBtn>
        </div>
        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "det" && <DetViz/>}
          {tab === "fifa" && <FIFATriangle/>}
        </div>
      </div>
    </div>
  );
}
