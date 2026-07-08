import { useState, useCallback, useRef } from "react";

const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";

function cross3(u, v) {
  return [
    u[1]*v[2] - u[2]*v[1],
    -(u[0]*v[2] - u[2]*v[0]),
    u[0]*v[1] - u[1]*v[0]
  ];
}
function dot(a, b) { return a.reduce((s, v, i) => s + v*b[i], 0); }
function mag(v) { return Math.sqrt(v.reduce((s, x) => s + x*x, 0)); }
function normalize(v) { const m = mag(v); return m ? v.map(x => x/m) : v; }
function cross2d(u, v) { return u[0]*v[1] - u[1]*v[0]; }

function TabBtn({ active, children, onClick }) {
  return (
    <button onClick={onClick} style={{
      padding: "8px 14px", border: "none", borderRadius: 8, cursor: "pointer",
      background: active ? "#00d4ff18" : "transparent",
      color: active ? CYAN : "#888", fontWeight: active ? 700 : 400, fontSize: 13,
      borderBottom: active ? `2px solid ${CYAN}` : "2px solid transparent",
      transition: "all 0.2s"
    }}>{children}</button>
  );
}

function Stat({ label, value, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", justifyContent: "space-between", padding: "5px 0",
      borderBottom: "1px solid #1a1a2e", fontSize: 13 }}>
      <span style={{ color: "#888" }}>{label}</span>
      <span style={{ color, fontWeight: "bold", fontFamily: "monospace" }}>{value}</span>
    </div>
  );
}

function NumberInput({ label, value, onChange, min = -10, max = 10, step = 1, color = "#e0e0e0" }) {
  return (
    <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
      <span style={{ color, fontSize: 12, width: 24, textAlign: "right" }}>{label}</span>
      <input type="range" min={min} max={max} step={step} value={value}
        onChange={e => onChange(Number(e.target.value))}
        style={{ flex: 1, accentColor: color, height: 4 }}/>
      <span style={{ color, fontSize: 12, fontFamily: "monospace", width: 32, textAlign: "right" }}>{value}</span>
    </div>
  );
}

// ─── Cross Product Calculator ─────────────────────────────
function CrossProductCalc() {
  const [u, setU] = useState([1, 2, 3]);
  const [v, setV] = useState([4, 5, 6]);

  const result = cross3(u, v);
  const areaPara = mag(result);
  const areaTri = areaPara / 2;
  const dotURes = dot(u, result);
  const dotVRes = dot(v, result);

  const setComp = (vec, setVec, idx, val) => {
    const next = [...vec];
    next[idx] = val;
    setVec(next);
  };

  return (
    <div>
      <div style={{ padding: "12px 0", borderBottom: "1px solid #1a1a2e" }}>
        <div style={{ color: CYAN, fontSize: 12, fontWeight: 700, marginBottom: 6 }}>u = ({u.join(", ")})</div>
        {["x", "y", "z"].map((c, i) => (
          <NumberInput key={`u${i}`} label={c} value={u[i]} color={CYAN}
            onChange={val => setComp(u, setU, i, val)}/>
        ))}
      </div>
      <div style={{ padding: "12px 0", borderBottom: "1px solid #1a1a2e" }}>
        <div style={{ color: ORANGE, fontSize: 12, fontWeight: 700, marginBottom: 6 }}>v = ({v.join(", ")})</div>
        {["x", "y", "z"].map((c, i) => (
          <NumberInput key={`v${i}`} label={c} value={v[i]} color={ORANGE}
            onChange={val => setComp(v, setV, i, val)}/>
        ))}
      </div>

      <div style={{ padding: "12px 0" }}>
        <Stat label="u × v" value={`(${result.map(x => x.toFixed(0)).join(", ")})`} color={GREEN}/>
        <Stat label="||u × v|| (parallelogram area)" value={areaPara.toFixed(2)} color={GOLD}/>
        <Stat label="Triangle area" value={areaTri.toFixed(2)}/>
        <Stat label="u · (u × v)" value={dotURes.toFixed(1)} color={dotURes === 0 ? GREEN : PINK}/>
        <Stat label="v · (u × v)" value={dotVRes.toFixed(1)} color={dotVRes === 0 ? GREEN : PINK}/>

        <div style={{ marginTop: 10, padding: 10, background: "#111827", borderRadius: 8,
          fontSize: 12, color: "#888", lineHeight: 1.8 }}>
          <div><strong style={{ color: "#e0e0e0" }}>Step-by-step:</strong></div>
          <div><span style={{color:CYAN}}>i</span>: ({u[1]})({v[2]}) − ({u[2]})({v[1]}) = <span style={{color:GREEN}}>{result[0]}</span></div>
          <div><span style={{color:CYAN}}>j</span>: −[({u[0]})({v[2]}) − ({u[2]})({v[0]})] = <span style={{color:GREEN}}>{result[1]}</span></div>
          <div><span style={{color:CYAN}}>k</span>: ({u[0]})({v[1]}) − ({u[1]})({v[0]}) = <span style={{color:GREEN}}>{result[2]}</span></div>
        </div>

        {areaPara < 0.01 && (
          <div style={{ marginTop: 8, padding: 8, background: "#ff408118", borderRadius: 6,
            fontSize: 12, color: PINK }}>
            Cross product ≈ 0 → vectors are parallel!
          </div>
        )}
      </div>
    </div>
  );
}

// ─── 2D Area Visualizer ───────────────────────────────────
function AreaVisualizer() {
  const W = 380, H = 340;
  const cx = W / 2, cy = H / 2, scale = 35;
  const [u, setU] = useState([3, 1]);
  const [v, setV] = useState([1, 3]);
  const dragging = useRef(null);

  const toScreen = (x, y) => [cx + x * scale, cy - y * scale];
  const fromScreen = (sx, sy) => [Math.round((sx - cx) / scale * 2) / 2, Math.round((cy - sy) / scale * 2) / 2];

  const handlePointerDown = useCallback((which) => (e) => {
    dragging.current = which;
    e.target.setPointerCapture(e.pointerId);
  }, []);

  const handlePointerMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const [x, y] = fromScreen(e.clientX - rect.left, e.clientY - rect.top);
    if (dragging.current === "u") setU([x, y]);
    else setV([x, y]);
  }, []);

  const handlePointerUp = useCallback(() => { dragging.current = null; }, []);

  const crossVal = cross2d(u, v);
  const area = Math.abs(crossVal);
  const uS = toScreen(u[0], u[1]);
  const vS = toScreen(v[0], v[1]);
  const sumS = toScreen(u[0] + v[0], u[1] + v[1]);
  const oS = toScreen(0, 0);
  const signColor = crossVal > 0.01 ? GREEN : crossVal < -0.01 ? PINK : GOLD;
  const orient = crossVal > 0.01 ? "CCW" : crossVal < -0.01 ? "CW" : "Parallel";

  // Grid
  const gridLines = [];
  for (let i = -6; i <= 6; i++) {
    gridLines.push(<line key={`h${i}`} x1={0} y1={cy + i * scale} x2={W} y2={cy + i * scale} stroke="#1a1a2e" strokeWidth={1}/>);
    gridLines.push(<line key={`v${i}`} x1={cx + i * scale} y1={0} x2={cx + i * scale} y2={H} stroke="#1a1a2e" strokeWidth={1}/>);
  }

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handlePointerMove} onPointerUp={handlePointerUp}>
        {gridLines}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1.5}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1.5}/>

        {/* Parallelogram fill */}
        <polygon points={`${oS[0]},${oS[1]} ${uS[0]},${uS[1]} ${sumS[0]},${sumS[1]} ${vS[0]},${vS[1]}`}
          fill={signColor} fillOpacity={0.12} stroke={signColor} strokeWidth={1} strokeDasharray="4,3"/>

        {/* Vectors */}
        {[[oS, uS, CYAN, "u"], [oS, vS, ORANGE, "v"]].map(([from, to, c, l]) => {
          const dx = to[0]-from[0], dy = to[1]-from[1];
          const len = Math.sqrt(dx*dx+dy*dy);
          if (len < 2) return null;
          const ux = dx/len, uy = dy/len;
          return (
            <g key={l}>
              <line x1={from[0]} y1={from[1]} x2={to[0]-8*ux} y2={to[1]-8*uy}
                stroke={c} strokeWidth={2.5} strokeLinecap="round"/>
              <polygon points={`${to[0]},${to[1]} ${to[0]-10*ux+4*uy},${to[1]-10*uy-4*ux} ${to[0]-10*ux-4*uy},${to[1]-10*uy+4*ux}`} fill={c}/>
              <text x={to[0]+10*uy+4} y={to[1]-10*ux} fill={c} fontSize={14} fontWeight="bold">{l}</text>
            </g>
          );
        })}

        {/* Drag handles */}
        {[["u", uS, CYAN], ["v", vS, ORANGE]].map(([which, pos, c]) => (
          <circle key={which} cx={pos[0]} cy={pos[1]} r={10} fill={c} fillOpacity={0.25}
            stroke={c} strokeWidth={2} style={{ cursor: "grab", touchAction: "none" }}
            onPointerDown={handlePointerDown(which)}/>
        ))}
      </svg>

      <div style={{ padding: "10px 0" }}>
        <Stat label="u" value={`(${u[0]}, ${u[1]})`} color={CYAN}/>
        <Stat label="v" value={`(${v[0]}, ${v[1]})`} color={ORANGE}/>
        <Stat label="2D cross (signed area)" value={crossVal.toFixed(1)} color={signColor}/>
        <Stat label="Parallelogram area" value={area.toFixed(1)} color={GOLD}/>
        <Stat label="Triangle area" value={(area / 2).toFixed(1)}/>
        <Stat label="Orientation" value={orient} color={signColor}/>
      </div>
    </div>
  );
}

// ─── Lighting Simulator ───────────────────────────────────
function LightingSim() {
  const [tiltX, setTiltX] = useState(0);
  const [tiltY, setTiltY] = useState(0);
  const [lightAngle, setLightAngle] = useState(45);
  const [lightAzimuth, setLightAzimuth] = useState(0);

  // Surface normal from tilts (simplified)
  const nx = Math.sin(tiltX * Math.PI / 180);
  const ny = Math.sin(tiltY * Math.PI / 180);
  const nzSq = 1 - nx*nx - ny*ny;
  const nz = nzSq > 0 ? Math.sqrt(nzSq) : 0;
  const normal = normalize([nx, ny, nz]);

  // Light direction from spherical coords
  const lRad = lightAngle * Math.PI / 180;
  const lAz = lightAzimuth * Math.PI / 180;
  const light = normalize([Math.sin(lRad)*Math.cos(lAz), Math.sin(lRad)*Math.sin(lAz), Math.cos(lRad)]);

  const brightness = Math.max(0, dot(normal, light));

  const r = Math.round(40 + brightness * 160);
  const g = Math.round(50 + brightness * 200);
  const b = Math.round(80 + brightness * 175);
  const surfaceColor = `rgb(${r}, ${g}, ${b})`;

  // Simple 2D representation of the tilted surface
  const W = 380, H = 200;
  const cxS = W/2, cyS = H/2;
  const halfW = 80;

  // Project the 3D normal to 2D for display
  const projNx = normal[0] * 60;
  const projNy = -normal[2] * 60;
  const projLx = light[0] * 60;
  const projLy = -light[2] * 60;

  // Tilt the surface visually
  const skewX = tiltX * 0.6;
  const skewY = tiltY * 0.3;

  return (
    <div>
      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}>
        {/* Surface rectangle */}
        <g transform={`translate(${cxS}, ${cyS})`}>
          <rect x={-halfW} y={-30} width={halfW*2} height={60} rx={4}
            fill={surfaceColor} stroke="#555" strokeWidth={1}
            transform={`skewX(${skewX}) skewY(${skewY})`}/>

          {/* Normal arrow */}
          <line x1={0} y1={0} x2={projNx} y2={projNy}
            stroke={GREEN} strokeWidth={2.5} strokeLinecap="round"/>
          <circle cx={projNx} cy={projNy} r={4} fill={GREEN}/>
          <text x={projNx + 8} y={projNy - 5} fill={GREEN} fontSize={12} fontWeight="bold">n̂</text>

          {/* Light arrow */}
          <line x1={0} y1={0} x2={projLx} y2={projLy}
            stroke={GOLD} strokeWidth={2} strokeDasharray="4,3"/>
          <circle cx={projLx} cy={projLy} r={4} fill={GOLD}/>
          <text x={projLx + 8} y={projLy - 5} fill={GOLD} fontSize={12} fontWeight="bold">L̂</text>
        </g>

        {/* Brightness bar */}
        <rect x={20} y={H - 24} width={W - 40} height={10} rx={5} fill="#1a1a2e"/>
        <rect x={20} y={H - 24} width={(W - 40) * brightness} height={10} rx={5}
          fill={`hsl(${brightness * 120}, 80%, ${30 + brightness * 40}%)`}/>
        <text x={W/2} y={H - 28} fill="#e0e0e0" fontSize={11} textAnchor="middle" fontWeight="bold">
          Brightness: {(brightness * 100).toFixed(0)}%
        </text>
      </svg>

      <div style={{ padding: "8px 0" }}>
        <div style={{ color: "#888", fontSize: 11, marginBottom: 4 }}>Surface tilt</div>
        <NumberInput label="↔" value={tiltX} onChange={setTiltX} min={-80} max={80} color={GREEN}/>
        <NumberInput label="↕" value={tiltY} onChange={setTiltY} min={-80} max={80} color={GREEN}/>
        <div style={{ color: "#888", fontSize: 11, marginTop: 8, marginBottom: 4 }}>Light direction</div>
        <NumberInput label="θ" value={lightAngle} onChange={setLightAngle} min={0} max={90} color={GOLD}/>
        <NumberInput label="φ" value={lightAzimuth} onChange={setLightAzimuth} min={-180} max={180} color={GOLD}/>
      </div>

      <div style={{ padding: "4px 0" }}>
        <Stat label="Normal n̂" value={`(${normal.map(x=>x.toFixed(2)).join(", ")})`} color={GREEN}/>
        <Stat label="Light L̂" value={`(${light.map(x=>x.toFixed(2)).join(", ")})`} color={GOLD}/>
        <Stat label="n̂ · L̂ (brightness)" value={brightness.toFixed(3)}
          color={brightness > 0.5 ? GREEN : brightness > 0 ? GOLD : PINK}/>
      </div>

      <div style={{ marginTop: 6, padding: 10, background: "#111827", borderRadius: 8,
        fontSize: 12, color: "#888", lineHeight: 1.6 }}>
        brightness = max(0, n̂ · L̂) = max(0, {dot(normal, light).toFixed(3)}) = <span style={{
          color: brightness > 0.5 ? GREEN : brightness > 0 ? GOLD : PINK,
          fontWeight: "bold"
        }}>{brightness.toFixed(3)}</span>
        {brightness < 0.01 && <div style={{ color: PINK, marginTop: 4 }}>Surface faces away from light → in shadow</div>}
      </div>
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("calc");

  return (
    <div style={{
      minHeight: "100vh", background: "#0a0a14", display: "flex",
      alignItems: "center", justifyContent: "center", padding: 16,
      fontFamily: "system-ui, sans-serif"
    }}>
      <div style={{ background: "#0f1117", borderRadius: 16, overflow: "hidden",
        maxWidth: 440, width: "100%" }}>
        <div style={{ padding: "16px 20px 8px", borderBottom: "1px solid #1a1a2e" }}>
          <h2 style={{ margin: 0, color: "#e0e0e0", fontSize: 17, fontWeight: 700 }}>
            Cross Product Explorer
          </h2>
          <p style={{ margin: "4px 0 0", color: "#555", fontSize: 12 }}>Session 3 — Interactive Tools</p>
        </div>

        <div style={{ display: "flex", gap: 2, padding: "8px 16px",
          borderBottom: "1px solid #1a1a2e", flexWrap: "wrap" }}>
          <TabBtn active={tab === "calc"} onClick={() => setTab("calc")}>Calculator</TabBtn>
          <TabBtn active={tab === "area"} onClick={() => setTab("area")}>2D Area</TabBtn>
          <TabBtn active={tab === "light"} onClick={() => setTab("light")}>Lighting</TabBtn>
        </div>

        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "calc" && <CrossProductCalc/>}
          {tab === "area" && <AreaVisualizer/>}
          {tab === "light" && <LightingSim/>}
        </div>
      </div>
    </div>
  );
}
