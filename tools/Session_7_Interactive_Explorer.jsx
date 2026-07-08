import { useState, useMemo, useCallback, useRef } from "react";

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

function NumBox({ value, onChange, color = "#e0e0e0", w = 48 }) {
  return (
    <input type="number" step="0.5" value={value}
      onChange={e => onChange(Number(e.target.value) || 0)}
      style={{
        width: w, padding: "4px 6px", textAlign: "center",
        background: "#111827", border: `1px solid ${color}33`,
        borderRadius: 4, color, fontSize: 13, fontFamily: "monospace",
        outline: "none"
      }}/>
  );
}

function MatrixDisplay({ M, color = "#e0e0e0", label }) {
  return (
    <div style={{ textAlign: "center" }}>
      {label && <div style={{ fontSize: 11, color: "#888", marginBottom: 2 }}>{label}</div>}
      <div style={{ display: "inline-flex", borderLeft: `2px solid ${color}`, borderRight: `2px solid ${color}`,
        padding: "4px 8px", borderRadius: 2, flexDirection: "column", gap: 2 }}>
        {M.map((row, i) => (
          <div key={i} style={{ display: "flex", gap: 8 }}>
            {row.map((val, j) => (
              <span key={j} style={{ color, fontFamily: "monospace", fontSize: 13, width: 40, textAlign: "right" }}>
                {Number.isInteger(val) ? val : val.toFixed(2)}
              </span>
            ))}
          </div>
        ))}
      </div>
    </div>
  );
}

// ─── Transformation Visualizer ──────────────────────────
function TransformViz() {
  const W = 380, H = 340;
  const cx = W / 2, cy = H / 2, scale = 50;

  const [a, setA] = useState(1);
  const [b, setB] = useState(0);
  const [c, setC] = useState(0);
  const [d, setD] = useState(1);

  const M = [[a, b], [c, d]];
  const det = a * d - b * c;

  const toScreen = (x, y) => [cx + x * scale, cy - y * scale];

  // Grid points
  const gridPts = useMemo(() => {
    const pts = [];
    for (let i = -3; i <= 3; i += 0.5) {
      for (let j = -3; j <= 3; j += 0.5) {
        pts.push([i, j]);
      }
    }
    return pts;
  }, []);

  // Transformed points
  const transformedPts = gridPts.map(([x, y]) => [a*x + b*y, c*x + d*y]);

  // Unit circle
  const circle = useMemo(() => {
    const pts = [];
    for (let i = 0; i <= 100; i++) {
      const t = (i / 100) * Math.PI * 2;
      pts.push([Math.cos(t), Math.sin(t)]);
    }
    return pts;
  }, []);

  const tCircle = circle.map(([x, y]) => [a*x + b*y, c*x + d*y]);

  // Transformed basis vectors
  const e1t = [a, c]; // M * [1,0]
  const e2t = [b, d]; // M * [0,1]

  const dragging = useRef(null);
  const handleDown = (w) => (e) => { dragging.current = w; e.target.setPointerCapture(e.pointerId); };
  const handleMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    const x = Math.round(((e.clientX - rect.left) - cx) / scale * 4) / 4;
    const y = Math.round((cy - (e.clientY - rect.top)) / scale * 4) / 4;
    if (dragging.current === "e1") { setA(x); setC(y); }
    else { setB(x); setD(y); }
  }, []);
  const handleUp = () => { dragging.current = null; };

  const e1s = toScreen(e1t[0], e1t[1]);
  const e2s = toScreen(e2t[0], e2t[1]);
  const os = toScreen(0, 0);

  // Grid lines
  const sgrid = [];
  for (let i = -3; i <= 3; i++) {
    sgrid.push(<line key={`v${i}`} x1={cx+i*scale} y1={0} x2={cx+i*scale} y2={H} stroke="#1a1a2e" strokeWidth={0.5}/>);
    sgrid.push(<line key={`h${i}`} x1={0} y1={cy+i*scale} x2={W} y2={cy+i*scale} stroke="#1a1a2e" strokeWidth={0.5}/>);
  }

  const presets = [
    { label: "Identity", v: [1,0,0,1] },
    { label: "Rot 45°", v: [0.71,-0.71,0.71,0.71] },
    { label: "Scale", v: [2,0,0,0.5] },
    { label: "Shear", v: [1,1,0,1] },
    { label: "Reflect", v: [-1,0,0,1] },
    { label: "Project", v: [1,0,0,0] },
  ];

  return (
    <div>
      <div style={{ display: "flex", gap: 3, marginBottom: 6, flexWrap: "wrap" }}>
        {presets.map(p => (
          <button key={p.label} onClick={() => { setA(p.v[0]); setB(p.v[1]); setC(p.v[2]); setD(p.v[3]); }}
            style={{ padding: "3px 8px", background: "#111827", border: "1px solid #333",
              borderRadius: 4, color: "#888", fontSize: 10, cursor: "pointer" }}>
            {p.label}
          </button>
        ))}
      </div>

      <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8 }}
        onPointerMove={handleMove} onPointerUp={handleUp}>
        {sgrid}
        <line x1={0} y1={cy} x2={W} y2={cy} stroke="#333" strokeWidth={1}/>
        <line x1={cx} y1={0} x2={cx} y2={H} stroke="#333" strokeWidth={1}/>

        {/* Original circle (faint) */}
        <path d={circle.map(([x,y], i) => {
          const [sx,sy] = toScreen(x,y);
          return `${i===0?"M":"L"} ${sx} ${sy}`;
        }).join(" ") + " Z"} fill="none" stroke="#333" strokeWidth={1}/>

        {/* Transformed dots */}
        {transformedPts.map(([x,y], i) => {
          const [sx,sy] = toScreen(x,y);
          return (Math.abs(sx-cx) < W/2 && Math.abs(sy-cy) < H/2)
            ? <circle key={i} cx={sx} cy={sy} r={1.5} fill={CYAN} opacity={0.3}/> : null;
        })}

        {/* Transformed circle */}
        <path d={tCircle.map(([x,y], i) => {
          const [sx,sy] = toScreen(x,y);
          return `${i===0?"M":"L"} ${sx} ${sy}`;
        }).join(" ") + " Z"} fill="none" stroke={ORANGE} strokeWidth={2}/>

        {/* Transformed basis vectors */}
        {[[e1s, CYAN, "Me₁"], [e2s, GREEN, "Me₂"]].map(([pos, col, lbl]) => (
          <g key={lbl}>
            <line x1={os[0]} y1={os[1]} x2={pos[0]} y2={pos[1]} stroke={col} strokeWidth={2.5} strokeLinecap="round"/>
            <circle cx={pos[0]} cy={pos[1]} r={5} fill={col}/>
            <text x={pos[0]+8} y={pos[1]-6} fill={col} fontSize={11} fontWeight="bold">{lbl}</text>
          </g>
        ))}

        {/* Drag handles */}
        <circle cx={e1s[0]} cy={e1s[1]} r={12} fill={CYAN} fillOpacity={0.15} stroke={CYAN} strokeWidth={1.5}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("e1")}/>
        <circle cx={e2s[0]} cy={e2s[1]} r={12} fill={GREEN} fillOpacity={0.15} stroke={GREEN} strokeWidth={1.5}
          style={{ cursor: "grab", touchAction: "none" }} onPointerDown={handleDown("e2")}/>
      </svg>

      <div style={{ display: "flex", gap: 12, padding: "8px 0", alignItems: "center", justifyContent: "center" }}>
        <MatrixDisplay M={M} color="#e0e0e0" label="M"/>
        <div>
          <div style={{ fontSize: 12, color: det > 0 ? GREEN : det < 0 ? PINK : GOLD, fontWeight: "bold" }}>
            det = {det.toFixed(2)}
          </div>
          <div style={{ fontSize: 10, color: "#888" }}>
            {Math.abs(det) < 0.01 ? "Singular (collapses space)" : det < 0 ? "Flips orientation" : "Preserves orientation"}
          </div>
        </div>
      </div>

      <div style={{ fontSize: 11, color: "#555", textAlign: "center" }}>
        Drag <span style={{color:CYAN}}>Me₁</span> and <span style={{color:GREEN}}>Me₂</span> to reshape the transformation
      </div>
    </div>
  );
}

// ─── Multiplication Calculator ──────────────────────────
function MultCalc() {
  const [A, setA] = useState([[1,2],[3,4]]);
  const [B, setB] = useState([[5,6],[7,8]]);

  const setEntry = (mat, setMat, i, j, val) => {
    const next = mat.map(r => [...r]);
    next[i][j] = val;
    setMat(next);
  };

  const canMul = A[0].length === B.length;
  const C = canMul ? A.map(row =>
    B[0].map((_, j) => row.reduce((s, a, k) => s + a * B[k][j], 0))
  ) : null;

  const [highlight, setHighlight] = useState(null);

  return (
    <div>
      <div style={{ display: "flex", gap: 8, alignItems: "center", justifyContent: "center", flexWrap: "wrap", padding: "8px 0" }}>
        {/* Matrix A */}
        <div style={{ textAlign: "center" }}>
          <div style={{ fontSize: 11, color: CYAN, fontWeight: 700, marginBottom: 4 }}>A ({A.length}×{A[0].length})</div>
          <div style={{ display: "inline-flex", flexDirection: "column", gap: 3,
            borderLeft: `2px solid ${CYAN}`, borderRight: `2px solid ${CYAN}`, padding: "4px 6px" }}>
            {A.map((row, i) => (
              <div key={i} style={{ display: "flex", gap: 3 }}>
                {row.map((v, j) => (
                  <NumBox key={j} value={v} onChange={val => setEntry(A, setA, i, j, val)} color={CYAN} w={40}/>
                ))}
              </div>
            ))}
          </div>
        </div>

        <span style={{ color: "#888", fontSize: 18 }}>×</span>

        {/* Matrix B */}
        <div style={{ textAlign: "center" }}>
          <div style={{ fontSize: 11, color: ORANGE, fontWeight: 700, marginBottom: 4 }}>B ({B.length}×{B[0].length})</div>
          <div style={{ display: "inline-flex", flexDirection: "column", gap: 3,
            borderLeft: `2px solid ${ORANGE}`, borderRight: `2px solid ${ORANGE}`, padding: "4px 6px" }}>
            {B.map((row, i) => (
              <div key={i} style={{ display: "flex", gap: 3 }}>
                {row.map((v, j) => (
                  <NumBox key={j} value={v} onChange={val => setEntry(B, setB, i, j, val)} color={ORANGE} w={40}/>
                ))}
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Result */}
      {canMul && C ? (
        <div style={{ textAlign: "center", padding: "8px 0" }}>
          <div style={{ fontSize: 11, color: GREEN, fontWeight: 700, marginBottom: 4 }}>
            Result ({A.length}×{B[0].length})
          </div>
          <MatrixDisplay M={C} color={GREEN}/>

          {/* Step-by-step for highlighted cell */}
          <div style={{ display: "flex", gap: 4, justifyContent: "center", marginTop: 8, flexWrap: "wrap" }}>
            {C.map((row, i) => row.map((val, j) => (
              <button key={`${i}${j}`}
                onMouseEnter={() => setHighlight([i,j])}
                onMouseLeave={() => setHighlight(null)}
                style={{
                  padding: "4px 8px", background: highlight?.[0]===i && highlight?.[1]===j ? "#00d4ff22" : "#111827",
                  border: "1px solid #333", borderRadius: 4, color: GREEN,
                  fontFamily: "monospace", fontSize: 12, cursor: "pointer"
                }}>
                C[{i},{j}] = {val}
              </button>
            )))}
          </div>

          {highlight && (
            <div style={{ marginTop: 6, padding: 8, background: "#111827", borderRadius: 6, fontSize: 12, color: "#888" }}>
              <span style={{color:CYAN}}>Row {highlight[0]}</span> · <span style={{color:ORANGE}}>Col {highlight[1]}</span> ={" "}
              {A[highlight[0]].map((a, k) => (
                <span key={k}>
                  {k > 0 && " + "}
                  <span style={{color:CYAN}}>{a}</span>×<span style={{color:ORANGE}}>{B[k][highlight[1]]}</span>
                </span>
              ))} = <span style={{color:GREEN, fontWeight:"bold"}}>{C[highlight[0]][highlight[1]]}</span>
            </div>
          )}
        </div>
      ) : (
        <div style={{ padding: 10, background: "#ff408118", borderRadius: 6, fontSize: 12, color: PINK, textAlign: "center" }}>
          Cannot multiply: A has {A[0].length} columns but B has {B.length} rows — inner dimensions don't match!
        </div>
      )}
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("transform");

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
            Matrix Explorer
          </h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 7 — Fundamentals & Multiplication</p>
        </div>

        <div style={{ display: "flex", gap: 2, padding: "6px 16px", borderBottom: "1px solid #1a1a2e" }}>
          <TabBtn active={tab === "transform"} onClick={() => setTab("transform")}>Transformation</TabBtn>
          <TabBtn active={tab === "multiply"} onClick={() => setTab("multiply")}>Multiply</TabBtn>
        </div>

        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "transform" && <TransformViz/>}
          {tab === "multiply" && <MultCalc/>}
        </div>
      </div>
    </div>
  );
}
