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

// ─── Transform Visualizer ───────────────────────────────
function TransformViz() {
  const W = 390, H = 340;
  const cx = W/2, cy = H/2, sc = 50;
  const [a, setA] = useState(1);
  const [b, setB] = useState(0);
  const [c, setC] = useState(0);
  const [d, setD] = useState(1);

  const toScreen = (x, y) => [cx + x*sc, cy - y*sc];
  const det = a*d - b*c;

  // Generate unit circle
  const circle = useMemo(() => {
    const pts = [];
    for (let i = 0; i <= 80; i++) {
      const t = (i/80)*Math.PI*2;
      pts.push([Math.cos(t), Math.sin(t)]);
    }
    return pts;
  }, []);

  const tCircle = circle.map(([x,y]) => toScreen(a*x+b*y, c*x+d*y));
  const oCircle = circle.map(([x,y]) => toScreen(x, y));

  // Grid dots
  const gridDots = useMemo(() => {
    const dots = [];
    for (let i = -3; i <= 3; i++) for (let j = -3; j <= 3; j++) dots.push([i, j]);
    return dots;
  }, []);

  const e1 = toScreen(a, c);
  const e2 = toScreen(b, d);
  const os = toScreen(0, 0);

  const dragging = useRef(null);
  const handleDown = (w) => (e) => { dragging.current = w; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const x = Math.round(((e.clientX - rect.left) - cx) / sc * 4) / 4;
    const y = Math.round((cy - (e.clientY - rect.top)) / sc * 4) / 4;
    if (dragging.current === "e1") { setA(x); setC(y); }
    else { setB(x); setD(y); }
  }, []);
  const handleUp = () => { dragging.current = null; };

  const presets = [
    { l: "Identity", v: [1,0,0,1] },
    { l: "Rot 30°", v: [0.866,-0.5,0.5,0.866] },
    { l: "Rot 90°", v: [0,-1,1,0] },
    { l: "Scale", v: [2,0,0,0.5] },
    { l: "Shear", v: [1,1,0,1] },
    { l: "Reflect x", v: [1,0,0,-1] },
    { l: "Reflect y=x", v: [0,1,1,0] },
    { l: "Project", v: [1,0,0,0] },
  ];

  // Classify the transformation
  const classify = () => {
    if (Math.abs(det) < 0.01) return ["Singular (collapses space)", PINK];
    if (Math.abs(det - 1) < 0.01 && Math.abs(a*a+c*c-1) < 0.01) return ["Rotation", GREEN];
    if (Math.abs(det + 1) < 0.01 && Math.abs(a*a+c*c-1) < 0.01) return ["Reflection", ORANGE];
    if (Math.abs(b) < 0.01 && Math.abs(c) < 0.01) return ["Diagonal (scaling)", CYAN];
    if ((Math.abs(a-1)<0.01 && Math.abs(d-1)<0.01) || (Math.abs(b)<0.01 && Math.abs(c)<0.01 && Math.abs(det-1)<0.01))
      return ["Shear", GOLD];
    return ["General", "#e0e0e0"];
  };
  const [typeName, typeColor] = classify();

  const sgrid = [];
  for (let i = -4; i <= 4; i++) {
    sgrid.push(<line key={`v${i}`} x1={cx+i*sc} y1={0} x2={cx+i*sc} y2={H} stroke="#151520" strokeWidth={0.5}/>);
    sgrid.push(<line key={`h${i}`} x1={0} y1={cy+i*sc} x2={W} y2={cy+i*sc} stroke="#151520" strokeWidth={0.5}/>);
  }

  return (
    <div>
      <div style={{ display: "flex", gap: 3, flexWrap: "wrap", marginBottom: 6 }}>
        {presets.map(p => (
          <button key={p.l} onClick={() => { setA(p.v[0]); setB(p.v[1]); setC(p.v[2]); setD(p.v[3]); }}
            style={{ padding: "3px 7px", background: "#111827", border: "1px solid #333",
              borderRadius: 4, color: "#888", fontSize: 10, cursor: "pointer" }}>
            {p.l}
          </button>
        ))}
      </div>

      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {sgrid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1}/>

        {/* Original circle */}
        <path d={oCircle.map((p,i) => `${i===0?"M":"L"} ${p[0]} ${p[1]}`).join(" ")+" Z"}
          fill="none" stroke="#444" strokeWidth={1}/>

        {/* Transformed grid dots */}
        {gridDots.map(([x,y], i) => {
          const [sx,sy] = toScreen(a*x+b*y, c*x+d*y);
          return (Math.abs(sx-cx)<W/2 && Math.abs(sy-cy)<H/2)
            ? <circle key={i} cx={sx} cy={sy} r={1.5} fill={CYAN} opacity={0.3}/> : null;
        })}

        {/* Transformed circle */}
        <path d={tCircle.map((p,i) => `${i===0?"M":"L"} ${p[0]} ${p[1]}`).join(" ")+" Z"}
          fill={ORANGE} fillOpacity={0.06} stroke={ORANGE} strokeWidth={2.5}/>

        {/* Basis vectors */}
        {[[e1, GREEN, "Me₁"], [e2, PINK, "Me₂"]].map(([pos, col, lbl]) => (
          <g key={lbl}>
            <line x1={os[0]} y1={os[1]} x2={pos[0]} y2={pos[1]} stroke={col} strokeWidth={2.5} strokeLinecap="round"/>
            <circle cx={pos[0]} cy={pos[1]} r={5} fill={col}/>
            <text x={pos[0]+8} y={pos[1]-6} fill={col} fontSize={11} fontWeight="bold">{lbl}</text>
          </g>
        ))}

        {/* Drag handles */}
        <circle cx={e1[0]} cy={e1[1]} r={12} fill={GREEN} fillOpacity={0.15} stroke={GREEN} strokeWidth={1.5}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("e1")}/>
        <circle cx={e2[0]} cy={e2[1]} r={12} fill={PINK} fillOpacity={0.15} stroke={PINK} strokeWidth={1.5}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("e2")}/>
      </svg>

      <div style={{ display: "flex", gap: 8, padding: "8px 0", alignItems: "center", justifyContent: "center" }}>
        <div style={{ borderLeft: `2px solid #e0e0e0`, borderRight: `2px solid #e0e0e0`, padding: "4px 10px" }}>
          <div style={{ display: "flex", gap: 12, fontFamily: "monospace", fontSize: 14 }}>
            <span style={{color:GREEN}}>{a.toFixed(2)}</span>
            <span style={{color:PINK}}>{b.toFixed(2)}</span>
          </div>
          <div style={{ display: "flex", gap: 12, fontFamily: "monospace", fontSize: 14 }}>
            <span style={{color:GREEN}}>{c.toFixed(2)}</span>
            <span style={{color:PINK}}>{d.toFixed(2)}</span>
          </div>
        </div>
        <div>
          <div style={{ fontSize: 12, color: det > 0 ? GREEN : det < 0 ? ORANGE : PINK, fontWeight: "bold" }}>
            det = {det.toFixed(2)}
          </div>
          <div style={{ fontSize: 10, color: typeColor }}>{typeName}</div>
        </div>
      </div>

      <div style={{ fontSize: 10, color: "#555", textAlign: "center" }}>
        Drag <span style={{color:GREEN}}>Me₁</span> and <span style={{color:PINK}}>Me₂</span> to reshape the transformation
      </div>
    </div>
  );
}

// ─── Composition Builder ────────────────────────────────
function CompositionBuilder() {
  const [angle1, setAngle1] = useState(30);
  const [scaleX, setScaleX] = useState(1.5);
  const [scaleY, setScaleY] = useState(0.8);
  const [order, setOrder] = useState("RS");

  const rad = angle1 * Math.PI / 180;
  const R = [[Math.cos(rad), -Math.sin(rad)], [Math.sin(rad), Math.cos(rad)]];
  const S = [[scaleX, 0], [0, scaleY]];

  const mmul = (A, B) => [
    [A[0][0]*B[0][0]+A[0][1]*B[1][0], A[0][0]*B[0][1]+A[0][1]*B[1][1]],
    [A[1][0]*B[0][0]+A[1][1]*B[1][0], A[1][0]*B[0][1]+A[1][1]*B[1][1]]
  ];

  const M = order === "RS" ? mmul(R, S) : mmul(S, R);
  const det = M[0][0]*M[1][1] - M[0][1]*M[1][0];

  const W = 370, H = 280;
  const cx = W/2, cy = H/2, sc = 45;
  const toScreen = (x, y) => [cx + x*sc, cy - y*sc];

  const circle = [];
  for (let i = 0; i <= 80; i++) {
    const t = (i/80)*Math.PI*2;
    circle.push([Math.cos(t), Math.sin(t)]);
  }
  const tCircle = circle.map(([x,y]) => toScreen(M[0][0]*x+M[0][1]*y, M[1][0]*x+M[1][1]*y));
  const oCircle = circle.map(([x,y]) => toScreen(x, y));

  const grid = [];
  for (let i = -3; i <= 3; i++) {
    grid.push(<line key={`v${i}`} x1={cx+i*sc} y1={0} x2={cx+i*sc} y2={H} stroke="#151520" strokeWidth={0.5}/>);
    grid.push(<line key={`h${i}`} x1={0} y1={cy+i*sc} x2={W} y2={cy+i*sc} stroke="#151520" strokeWidth={0.5}/>);
  }

  return (
    <div>
      <div style={{ display: "flex", gap: 6, marginBottom: 8 }}>
        {["RS", "SR"].map(o => (
          <button key={o} onClick={() => setOrder(o)} style={{
            padding: "5px 12px", background: order === o ? "#00d4ff22" : "#111827",
            border: `1px solid ${order === o ? CYAN : "#333"}`, borderRadius: 6,
            color: order === o ? CYAN : "#888", fontSize: 12, cursor: "pointer", fontWeight: order === o ? 700 : 400
          }}>
            {o === "RS" ? "Rotate then Scale" : "Scale then Rotate"}
          </button>
        ))}
      </div>

      <div style={{ display: "flex", flexDirection: "column", gap: 2, marginBottom: 6 }}>
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <span style={{ color: ORANGE, fontSize: 11, width: 50 }}>Angle</span>
          <input type="range" min={0} max={360} value={angle1} onChange={e => setAngle1(+e.target.value)}
            style={{ flex: 1, accentColor: ORANGE }}/>
          <span style={{ color: ORANGE, fontSize: 11, fontFamily: "monospace", width: 36 }}>{angle1}°</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <span style={{ color: GREEN, fontSize: 11, width: 50 }}>Scale X</span>
          <input type="range" min={0.1} max={3} step={0.1} value={scaleX} onChange={e => setScaleX(+e.target.value)}
            style={{ flex: 1, accentColor: GREEN }}/>
          <span style={{ color: GREEN, fontSize: 11, fontFamily: "monospace", width: 36 }}>{scaleX.toFixed(1)}</span>
        </div>
        <div style={{ display: "flex", alignItems: "center", gap: 6 }}>
          <span style={{ color: PINK, fontSize: 11, width: 50 }}>Scale Y</span>
          <input type="range" min={0.1} max={3} step={0.1} value={scaleY} onChange={e => setScaleY(+e.target.value)}
            style={{ flex: 1, accentColor: PINK }}/>
          <span style={{ color: PINK, fontSize: 11, fontFamily: "monospace", width: 36 }}>{scaleY.toFixed(1)}</span>
        </div>
      </div>

      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}>
        {grid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1}/>
        <path d={oCircle.map((p,i)=>`${i===0?"M":"L"} ${p[0]} ${p[1]}`).join(" ")+" Z"}
          fill="none" stroke="#444" strokeWidth={1}/>
        <path d={tCircle.map((p,i)=>`${i===0?"M":"L"} ${p[0]} ${p[1]}`).join(" ")+" Z"}
          fill={CYAN} fillOpacity={0.08} stroke={CYAN} strokeWidth={2.5}/>
      </svg>

      <Stat label="Order" value={order === "RS" ? "R·S (rotate then scale)" : "S·R (scale then rotate)"} color={CYAN}/>
      <Stat label="Combined matrix" value={`[[${M[0].map(v=>v.toFixed(2)).join(", ")}], [${M[1].map(v=>v.toFixed(2)).join(", ")}]]`}/>
      <Stat label="det" value={det.toFixed(3)} color={det > 0 ? GREEN : PINK}/>
    </div>
  );
}

export default function App() {
  const [tab, setTab] = useState("transform");
  return (
    <div style={{
      minHeight: "100vh", background: "#0a0a14", display: "flex",
      alignItems: "center", justifyContent: "center", padding: 16,
      fontFamily: "system-ui, sans-serif"
    }}>
      <div style={{ background: "#0f1117", borderRadius: 16, overflow: "hidden", maxWidth: 430, width: "100%" }}>
        <div style={{ padding: "14px 20px 6px", borderBottom: "1px solid #1a1a2e" }}>
          <h2 style={{ margin: 0, color: "#e0e0e0", fontSize: 17, fontWeight: 700 }}>Transformation Lab</h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 10 — Linear Transformations</p>
        </div>
        <div style={{ display: "flex", gap: 2, padding: "6px 16px", borderBottom: "1px solid #1a1a2e" }}>
          <TabBtn active={tab === "transform"} onClick={() => setTab("transform")}>Transform</TabBtn>
          <TabBtn active={tab === "compose"} onClick={() => setTab("compose")}>Compose</TabBtn>
        </div>
        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "transform" && <TransformViz/>}
          {tab === "compose" && <CompositionBuilder/>}
        </div>
      </div>
    </div>
  );
}
