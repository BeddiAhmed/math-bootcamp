import { useState, useCallback, useRef, useMemo } from "react";

const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";
const PURPLE = "#b388ff";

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

function solve2x2(a, b, c, d, e, f) {
  const det = a*d - b*c;
  if (Math.abs(det) < 1e-10) return null;
  return [(e*d - b*f)/det, (a*f - e*c)/det];
}

function Arrow({ from, to, color, width = 2, label, labelOff }) {
  const dx = to[0]-from[0], dy = to[1]-from[1];
  const len = Math.sqrt(dx*dx+dy*dy);
  if (len < 2) return null;
  const ux = dx/len, uy = dy/len;
  const lox = labelOff?.[0] || 8, loy = labelOff?.[1] || -8;
  return (
    <g>
      <line x1={from[0]} y1={from[1]} x2={to[0]-7*ux} y2={to[1]-7*uy}
        stroke={color} strokeWidth={width} strokeLinecap="round"/>
      <polygon points={`${to[0]},${to[1]} ${to[0]-9*ux+3.5*uy},${to[1]-9*uy-3.5*ux} ${to[0]-9*ux-3.5*uy},${to[1]-9*uy+3.5*ux}`} fill={color}/>
      {label && <text x={to[0]+lox} y={to[1]+loy} fill={color} fontSize={12} fontWeight="bold" fontFamily="monospace">{label}</text>}
    </g>
  );
}

// ─── Basis Grid Explorer ────────────────────────────────
function BasisGridExplorer() {
  const W = 390, H = 350;
  const cx = W/2, cy = H/2, scale = 40;

  const [b1, setB1] = useState([1.5, 0.5]);
  const [b2, setB2] = useState([-0.5, 1.5]);
  const [vx, setVx] = useState(2);
  const [vy, setVy] = useState(1.5);

  const toScreen = (x, y) => [cx + x*scale, cy - y*scale];
  const fromScreen = (sx, sy) => [(sx-cx)/scale, (cy-sy)/scale];

  const os = toScreen(0, 0);
  const b1s = toScreen(b1[0], b1[1]);
  const b2s = toScreen(b2[0], b2[1]);
  const vs = toScreen(vx, vy);

  const det = b1[0]*b2[1] - b1[1]*b2[0];
  const coords = Math.abs(det) > 0.01
    ? solve2x2(b1[0], b2[0], b1[1], b2[1], vx, vy) : null;

  const dragging = useRef(null);
  const handleDown = (w) => (e) => { dragging.current = w; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const [x, y] = fromScreen(e.clientX - rect.left, e.clientY - rect.top);
    const snap = (v) => Math.round(v * 4) / 4;
    if (dragging.current === "b1") setB1([snap(x), snap(y)]);
    else if (dragging.current === "b2") setB2([snap(x), snap(y)]);
    else { setVx(snap(x)); setVy(snap(y)); }
  }, []);
  const handleUp = () => { dragging.current = null; };

  // Grid lines
  const gridLines = useMemo(() => {
    const lines = [];
    if (Math.abs(det) < 0.01) return lines;
    for (let i = -8; i <= 8; i++) {
      // Lines along b2 direction at b1 intervals
      const p1 = [i*b1[0] - 8*b2[0], i*b1[1] - 8*b2[1]];
      const p2 = [i*b1[0] + 8*b2[0], i*b1[1] + 8*b2[1]];
      lines.push({ x1: p1[0], y1: p1[1], x2: p2[0], y2: p2[1], c: CYAN });
      // Lines along b1 direction at b2 intervals
      const q1 = [i*b2[0] - 8*b1[0], i*b2[1] - 8*b1[1]];
      const q2 = [i*b2[0] + 8*b1[0], i*b2[1] + 8*b1[1]];
      lines.push({ x1: q1[0], y1: q1[1], x2: q2[0], y2: q2[1], c: ORANGE });
    }
    return lines;
  }, [b1, b2, det]);

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {/* Basis grid */}
        {gridLines.map((l, i) => {
          const s1 = toScreen(l.x1, l.y1);
          const s2 = toScreen(l.x2, l.y2);
          return <line key={i} x1={s1[0]} y1={s1[1]} x2={s2[0]} y2={s2[1]}
            stroke={l.c} strokeWidth={0.6} opacity={0.18}/>;
        })}

        {/* Standard grid faint */}
        {[-4,-3,-2,-1,0,1,2,3,4].map(i => (
          <g key={`sg${i}`}>
            <line x1={cx+i*scale} y1={0} x2={cx+i*scale} y2={H} stroke="#222" strokeWidth={0.5}/>
            <line x1={0} y1={cy+i*scale} x2={W} y2={cy+i*scale} stroke="#222" strokeWidth={0.5}/>
          </g>
        ))}

        {/* Axes */}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#444" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#444" strokeWidth={1}/>

        {/* Decomposition tip-to-tail */}
        {coords && (() => {
          const sv1 = toScreen(coords[0]*b1[0], coords[0]*b1[1]);
          const sv2end = toScreen(coords[0]*b1[0]+coords[1]*b2[0], coords[0]*b1[1]+coords[1]*b2[1]);
          return (
            <g>
              <line x1={os[0]} y1={os[1]} x2={sv1[0]} y2={sv1[1]}
                stroke={CYAN} strokeWidth={2} strokeDasharray="5,3" opacity={0.6}/>
              <line x1={sv1[0]} y1={sv1[1]} x2={sv2end[0]} y2={sv2end[1]}
                stroke={ORANGE} strokeWidth={2} strokeDasharray="5,3" opacity={0.6}/>
            </g>
          );
        })()}

        {/* Basis vectors */}
        <Arrow from={os} to={b1s} color={CYAN} width={2.5} label="b₁"/>
        <Arrow from={os} to={b2s} color={ORANGE} width={2.5} label="b₂"/>

        {/* Target vector */}
        <Arrow from={os} to={vs} color={GREEN} width={2.5} label="v"/>

        {/* Drag handles */}
        {[["b1", b1s, CYAN], ["b2", b2s, ORANGE], ["v", vs, GREEN]].map(([w, pos, c]) => (
          <circle key={w} cx={pos[0]} cy={pos[1]} r={9} fill={c} fillOpacity={0.25}
            stroke={c} strokeWidth={2} style={{ cursor: "grab", touchAction: "none" }}
            onPointerDown={handleDown(w)}/>
        ))}
      </svg>

      <div style={{ padding: "6px 0" }}>
        <Stat label="b₁" value={`(${b1[0]}, ${b1[1]})`} color={CYAN}/>
        <Stat label="b₂" value={`(${b2[0]}, ${b2[1]})`} color={ORANGE}/>
        <Stat label="v (standard)" value={`(${vx}, ${vy})`} color={GREEN}/>
        {coords ? (
          <Stat label="[v]_B (basis coords)" value={`(${coords[0].toFixed(2)}, ${coords[1].toFixed(2)})`} color={GOLD}/>
        ) : (
          <Stat label="[v]_B" value="undefined (parallel!)" color={PINK}/>
        )}
        <Stat label="det(B)" value={det.toFixed(2)} color={Math.abs(det) > 0.01 ? GREEN : PINK}/>
      </div>

      {coords && (
        <div style={{ padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888", marginTop: 4 }}>
          <span style={{color:GREEN}}>v</span> = <span style={{color:GOLD}}>{coords[0].toFixed(2)}</span>·<span style={{color:CYAN}}>b₁</span> + <span style={{color:GOLD}}>{coords[1].toFixed(2)}</span>·<span style={{color:ORANGE}}>b₂</span>
          <div style={{ marginTop: 4, color: "#555" }}>Drag b₁, b₂ to reshape the grid. Drag v to see its coordinates change.</div>
        </div>
      )}
    </div>
  );
}

// ─── Orthonormal Demo ───────────────────────────────────
function OrthoDemo() {
  const [angleDeg, setAngleDeg] = useState(30);
  const W = 390, H = 320;
  const cx = W/2, cy = H/2, scale = 80;

  const rad = angleDeg * Math.PI / 180;
  const q1 = [Math.cos(rad), Math.sin(rad)];
  const q2 = [-Math.sin(rad), Math.cos(rad)];

  const toScreen = (x, y) => [cx + x*scale, cy - y*scale];
  const os = toScreen(0, 0);

  // Test vector
  const v = [2, 1];
  const c1 = v[0]*q1[0] + v[1]*q1[1]; // dot product
  const c2 = v[0]*q2[0] + v[1]*q2[1];

  const vs = toScreen(v[0], v[1]);
  const q1s = toScreen(q1[0], q1[1]);
  const q2s = toScreen(q2[0], q2[1]);

  // Grid lines for this basis
  const gridLines = [];
  for (let i = -4; i <= 4; i++) {
    const p1 = [i*q1[0]-4*q2[0], i*q1[1]-4*q2[1]];
    const p2 = [i*q1[0]+4*q2[0], i*q1[1]+4*q2[1]];
    gridLines.push([toScreen(p1[0],p1[1]), toScreen(p2[0],p2[1]), CYAN]);
    const r1 = [i*q2[0]-4*q1[0], i*q2[1]-4*q1[1]];
    const r2 = [i*q2[0]+4*q1[0], i*q2[1]+4*q1[1]];
    gridLines.push([toScreen(r1[0],r1[1]), toScreen(r2[0],r2[1]), ORANGE]);
  }

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}>
        {gridLines.map(([s, e, c], i) => (
          <line key={i} x1={s[0]} y1={s[1]} x2={e[0]} y2={e[1]}
            stroke={c} strokeWidth={0.6} opacity={0.15}/>
        ))}

        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1}/>

        {/* Right angle marker */}
        {(() => {
          const s = 12;
          const p1 = [os[0]+q1[0]*s*scale/80, os[1]-q1[1]*s*scale/80];
          const p2 = [os[0]+q2[0]*s*scale/80, os[1]-q2[1]*s*scale/80];
          const corner = [p1[0]+q2[0]*s*scale/80, p1[1]-q2[1]*s*scale/80];
          return <polyline points={`${p1[0]},${p1[1]} ${corner[0]},${corner[1]} ${p2[0]},${p2[1]}`}
            fill="none" stroke={GOLD} strokeWidth={1.5}/>;
        })()}

        <Arrow from={os} to={q1s} color={CYAN} width={2.5} label="q₁"/>
        <Arrow from={os} to={q2s} color={ORANGE} width={2.5} label="q₂"/>
        <Arrow from={os} to={vs} color={GREEN} width={2.5} label="v"/>

        <text x={10} y={20} fill={GOLD} fontSize={11} fontWeight="bold">
          Rotate: {angleDeg}°
        </text>
      </svg>

      <div style={{ display: "flex", alignItems: "center", gap: 6, padding: "6px 0" }}>
        <span style={{ color: GOLD, fontSize: 11, width: 44 }}>Angle</span>
        <input type="range" min={0} max={360} step={1} value={angleDeg}
          onChange={e => setAngleDeg(Number(e.target.value))}
          style={{ flex: 1, accentColor: GOLD }}/>
        <span style={{ color: GOLD, fontSize: 12, fontFamily: "monospace", width: 36 }}>{angleDeg}°</span>
      </div>

      <Stat label="q₁" value={`(${q1[0].toFixed(3)}, ${q1[1].toFixed(3)})`} color={CYAN}/>
      <Stat label="q₂" value={`(${q2[0].toFixed(3)}, ${q2[1].toFixed(3)})`} color={ORANGE}/>
      <Stat label="q₁ · q₂" value={(q1[0]*q2[0]+q1[1]*q2[1]).toFixed(6)} color={GREEN}/>
      <Stat label="v = (2, 1)" value="" color={GREEN}/>
      <Stat label="c₁ = v · q₁" value={c1.toFixed(3)} color={CYAN}/>
      <Stat label="c₂ = v · q₂" value={c2.toFixed(3)} color={ORANGE}/>

      <div style={{ padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888", marginTop: 4 }}>
        Coordinates via <strong style={{color:GOLD}}>dot products only</strong> — no matrix inverse needed!
        <br/>Rotate the basis and watch coordinates change smoothly.
        <br/>The grid always stays perfectly square (orthonormal).
      </div>
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("grid");

  return (
    <div style={{
      minHeight: "100vh", background: "#0a0a14", display: "flex",
      alignItems: "center", justifyContent: "center", padding: 16,
      fontFamily: "system-ui, sans-serif"
    }}>
      <div style={{ background: "#0f1117", borderRadius: 16, overflow: "hidden",
        maxWidth: 430, width: "100%" }}>
        <div style={{ padding: "14px 20px 6px", borderBottom: "1px solid #1a1a2e" }}>
          <h2 style={{ margin: 0, color: "#e0e0e0", fontSize: 17, fontWeight: 700 }}>
            Change of Basis Explorer
          </h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 6 — Basis, Coordinates, Dimension</p>
        </div>

        <div style={{ display: "flex", gap: 2, padding: "6px 16px",
          borderBottom: "1px solid #1a1a2e" }}>
          <TabBtn active={tab === "grid"} onClick={() => setTab("grid")}>Basis Grid</TabBtn>
          <TabBtn active={tab === "ortho"} onClick={() => setTab("ortho")}>Orthonormal</TabBtn>
        </div>

        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "grid" && <BasisGridExplorer/>}
          {tab === "ortho" && <OrthoDemo/>}
        </div>
      </div>
    </div>
  );
}
