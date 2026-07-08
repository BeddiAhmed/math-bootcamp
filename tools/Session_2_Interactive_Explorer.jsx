import { useState, useCallback, useRef, useEffect } from "react";

const TAU = 2 * Math.PI;
const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";

function clamp(v, lo, hi) { return Math.max(lo, Math.min(hi, v)); }
function dot(u, v) { return u[0]*v[0] + u[1]*v[1]; }
function mag(v) { return Math.sqrt(v[0]**2 + v[1]**2); }
function angleDeg(u, v) {
  const cos = clamp(dot(u,v) / (mag(u)*mag(v) || 1), -1, 1);
  return Math.acos(cos) * 180 / Math.PI;
}
function cosSim(u, v) {
  const d = mag(u)*mag(v);
  return d === 0 ? 0 : dot(u,v)/d;
}
function proj(u, v) {
  const d = dot(v,v);
  if (d === 0) return [0,0];
  const s = dot(u,v)/d;
  return [s*v[0], s*v[1]];
}

function Canvas({ width, height, children, style }) {
  return <svg width={width} height={height} style={{ display:"block", ...style }}>{children}</svg>;
}

function Grid({ cx, cy, scale, w, h }) {
  const lines = [];
  const maxU = Math.ceil(w/(2*scale))+1;
  const maxV = Math.ceil(h/(2*scale))+1;
  for (let i=-maxU; i<=maxU; i++) {
    const x = cx+i*scale;
    lines.push(<line key={`vg${i}`} x1={x} y1={0} x2={x} y2={h} stroke="#1a1a2e" strokeWidth={1}/>);
  }
  for (let j=-maxV; j<=maxV; j++) {
    const y = cy+j*scale;
    lines.push(<line key={`hg${j}`} x1={0} y1={y} x2={w} y2={y} stroke="#1a1a2e" strokeWidth={1}/>);
  }
  lines.push(<line key="ax" x1={0} y1={cy} x2={w} y2={cy} stroke="#333" strokeWidth={1.5}/>);
  lines.push(<line key="ay" x1={cx} y1={0} x2={cx} y2={h} stroke="#333" strokeWidth={1.5}/>);
  return <g>{lines}</g>;
}

function Arrow({ from, to, color, width=2.5, label, labelOffset=[8,-8] }) {
  const dx = to[0]-from[0], dy = to[1]-from[1];
  const len = Math.sqrt(dx*dx+dy*dy);
  if (len < 1) return null;
  const ux = dx/len, uy = dy/len;
  const headLen = 10;
  const tip = to;
  const left = [tip[0]-headLen*ux+4*uy, tip[1]-headLen*uy-4*ux];
  const right = [tip[0]-headLen*ux-4*uy, tip[1]-headLen*uy+4*ux];
  return (
    <g>
      <line x1={from[0]} y1={from[1]} x2={to[0]-headLen*0.6*ux} y2={to[1]-headLen*0.6*uy}
        stroke={color} strokeWidth={width} strokeLinecap="round"/>
      <polygon points={`${tip[0]},${tip[1]} ${left[0]},${left[1]} ${right[0]},${right[1]}`} fill={color}/>
      {label && <text x={to[0]+labelOffset[0]} y={to[1]+labelOffset[1]} fill={color}
        fontSize={14} fontWeight="bold" fontFamily="monospace">{label}</text>}
    </g>
  );
}

function DragHandle({ x, y, onDrag, color, radius=10 }) {
  const dragging = useRef(false);
  const svgRef = useRef(null);

  const handlePointerDown = useCallback((e) => {
    dragging.current = true;
    e.target.setPointerCapture(e.pointerId);
  }, []);

  const handlePointerMove = useCallback((e) => {
    if (!dragging.current) return;
    const svg = e.target.closest("svg");
    const rect = svg.getBoundingClientRect();
    onDrag(e.clientX - rect.left, e.clientY - rect.top);
  }, [onDrag]);

  const handlePointerUp = useCallback(() => { dragging.current = false; }, []);

  return (
    <circle cx={x} cy={y} r={radius} fill={color} fillOpacity={0.3} stroke={color}
      strokeWidth={2} style={{ cursor:"grab", touchAction:"none" }}
      onPointerDown={handlePointerDown} onPointerMove={handlePointerMove} onPointerUp={handlePointerUp}/>
  );
}

function Stat({ label, value, color="#e0e0e0", unit="" }) {
  return (
    <div style={{ display:"flex", justifyContent:"space-between", padding:"6px 0",
      borderBottom:"1px solid #1a1a2e", fontSize:13 }}>
      <span style={{ color:"#888" }}>{label}</span>
      <span style={{ color, fontWeight:"bold", fontFamily:"monospace" }}>{value}{unit}</span>
    </div>
  );
}

function TabButton({ active, children, onClick }) {
  return (
    <button onClick={onClick} style={{
      padding:"8px 16px", border:"none", borderRadius:8, cursor:"pointer",
      background: active ? "#00d4ff22" : "transparent",
      color: active ? CYAN : "#888",
      fontWeight: active ? "bold" : "normal",
      fontSize: 13, transition:"all 0.2s",
      borderBottom: active ? `2px solid ${CYAN}` : "2px solid transparent"
    }}>{children}</button>
  );
}

// ─── Main Explorer ──────────────────────────────────────────
function DotProductExplorer() {
  const W = 420, H = 420;
  const cx = W/2, cy = H/2, scale = 40;
  const [u, setU] = useState([3, -2]);
  const [v, setV] = useState([2, 3]);
  const [tab, setTab] = useState("dot");

  const toScreen = (vx, vy) => [cx + vx*scale, cy - vy*scale];
  const fromScreen = (sx, sy) => [(sx-cx)/scale, (cy-sy)/scale];

  const handleDragU = useCallback((sx, sy) => {
    const [x, y] = fromScreen(sx, sy);
    setU([Math.round(x*2)/2, Math.round(y*2)/2]);
  }, []);

  const handleDragV = useCallback((sx, sy) => {
    const [x, y] = fromScreen(sx, sy);
    setV([Math.round(x*2)/2, Math.round(y*2)/2]);
  }, []);

  const uScreen = toScreen(u[0], u[1]);
  const vScreen = toScreen(v[0], v[1]);
  const dotVal = dot(u, v);
  const angle = angleDeg(u, v);
  const cosVal = cosSim(u, v);
  const projVec = proj(u, v);
  const projScreen = toScreen(projVec[0], projVec[1]);
  const magU = mag(u);
  const magV = mag(v);

  const dotSign = dotVal > 0 ? "positive" : dotVal < 0 ? "negative" : "zero";
  const signColor = dotVal > 0 ? GREEN : dotVal < 0 ? PINK : GOLD;

  // Arc for angle visualization
  const arcRadius = 35;
  const angleU = Math.atan2(-u[1], u[0]);
  const angleV = Math.atan2(-v[1], v[0]);

  return (
    <div style={{ background:"#0f1117", borderRadius:16, overflow:"hidden", maxWidth:460 }}>
      <div style={{ padding:"16px 20px 8px", borderBottom:"1px solid #1a1a2e" }}>
        <h2 style={{ margin:0, color:"#e0e0e0", fontSize:18, fontWeight:700 }}>
          Vector Explorer
        </h2>
        <p style={{ margin:"4px 0 0", color:"#666", fontSize:12 }}>
          Drag the endpoints to explore
        </p>
      </div>

      <div style={{ display:"flex", gap:4, padding:"8px 16px", borderBottom:"1px solid #1a1a2e", flexWrap:"wrap" }}>
        <TabButton active={tab==="dot"} onClick={()=>setTab("dot")}>Dot Product</TabButton>
        <TabButton active={tab==="angle"} onClick={()=>setTab("angle")}>Angle</TabButton>
        <TabButton active={tab==="proj"} onClick={()=>setTab("proj")}>Projection</TabButton>
        <TabButton active={tab==="cosine"} onClick={()=>setTab("cosine")}>Cos Similarity</TabButton>
      </div>

      <Canvas width={W} height={H} style={{ background:"#0a0a14" }}>
        <Grid cx={cx} cy={cy} scale={scale} w={W} h={H}/>

        {/* Projection visualization */}
        {tab === "proj" && (
          <g>
            {/* Extended v direction */}
            <line x1={cx} y1={cy} x2={cx + v[0]*scale*5/magV} y2={cy - v[1]*scale*5/magV}
              stroke={ORANGE} strokeWidth={1} strokeDasharray="4,4" opacity={0.3}/>
            <line x1={cx} y1={cy} x2={cx - v[0]*scale*5/magV} y2={cy + v[1]*scale*5/magV}
              stroke={ORANGE} strokeWidth={1} strokeDasharray="4,4" opacity={0.3}/>
            {/* Projection vector */}
            <Arrow from={[cx,cy]} to={projScreen} color={GREEN} width={3} label="proj" labelOffset={[4, 18]}/>
            {/* Dashed line from u to projection */}
            <line x1={uScreen[0]} y1={uScreen[1]} x2={projScreen[0]} y2={projScreen[1]}
              stroke={PINK} strokeWidth={1.5} strokeDasharray="5,4"/>
          </g>
        )}

        {/* Angle arc */}
        {tab === "angle" && magU > 0.1 && magV > 0.1 && (
          <path
            d={(() => {
              const a1 = Math.atan2(u[1], u[0]);
              const a2 = Math.atan2(v[1], v[0]);
              let start = a1, end = a2;
              if (end - start > Math.PI) start += TAU;
              if (start - end > Math.PI) end += TAU;
              const sx = cx + arcRadius * Math.cos(start);
              const sy = cy - arcRadius * Math.sin(start);
              const ex = cx + arcRadius * Math.cos(end);
              const ey = cy - arcRadius * Math.sin(end);
              const sweep = end > start ? 0 : 1;
              const large = Math.abs(end-start) > Math.PI ? 1 : 0;
              return `M ${sx} ${sy} A ${arcRadius} ${arcRadius} 0 ${large} ${sweep} ${ex} ${ey}`;
            })()}
            fill="none" stroke={GOLD} strokeWidth={2} opacity={0.7}
          />
        )}

        {/* Vectors */}
        <Arrow from={[cx,cy]} to={uScreen} color={CYAN} label={`u(${u[0]},${u[1]})`}/>
        <Arrow from={[cx,cy]} to={vScreen} color={ORANGE} label={`v(${v[0]},${v[1]})`}/>

        {/* Drag handles */}
        <DragHandle x={uScreen[0]} y={uScreen[1]} onDrag={handleDragU} color={CYAN}/>
        <DragHandle x={vScreen[0]} y={vScreen[1]} onDrag={handleDragV} color={ORANGE}/>
      </Canvas>

      {/* Stats panel */}
      <div style={{ padding:"12px 20px 16px" }}>
        {tab === "dot" && (
          <div>
            <Stat label="u · v" value={dotVal.toFixed(1)} color={signColor}/>
            <Stat label="Sign" value={dotSign} color={signColor}/>
            <Stat label="||u||" value={magU.toFixed(2)} color={CYAN}/>
            <Stat label="||v||" value={magV.toFixed(2)} color={ORANGE}/>
            <div style={{ marginTop:10, padding:10, background:"#111827", borderRadius:8, fontSize:12, color:"#888", lineHeight:1.6 }}>
              <span style={{color:CYAN}}>u</span> · <span style={{color:ORANGE}}>v</span>
              {" = "}({u[0]}×{v[0]}) + ({u[1]}×{v[1]}) = <span style={{color:signColor, fontWeight:"bold"}}>{dotVal}</span>
            </div>
          </div>
        )}

        {tab === "angle" && (
          <div>
            <Stat label="Angle θ" value={angle.toFixed(1)} color={GOLD} unit="°"/>
            <Stat label="cos(θ)" value={cosVal.toFixed(4)}/>
            <Stat label="u · v" value={dotVal.toFixed(1)} color={signColor}/>
            <div style={{ marginTop:10, padding:10, background:"#111827", borderRadius:8, fontSize:12, color:"#888", lineHeight:1.6 }}>
              θ = arccos(u·v / ||u||·||v||) = arccos({dotVal.toFixed(1)} / {(magU*magV).toFixed(2)}) = <span style={{color:GOLD,fontWeight:"bold"}}>{angle.toFixed(1)}°</span>
            </div>
          </div>
        )}

        {tab === "proj" && (
          <div>
            <Stat label="proj_v(u)" value={`(${projVec[0].toFixed(2)}, ${projVec[1].toFixed(2)})`} color={GREEN}/>
            <Stat label="Scalar proj" value={(dot(u,v)/magV).toFixed(2)}/>
            <Stat label="u · v" value={dotVal.toFixed(1)}/>
            <Stat label="||v||²" value={(magV**2).toFixed(1)}/>
            <div style={{ marginTop:10, padding:10, background:"#111827", borderRadius:8, fontSize:12, color:"#888", lineHeight:1.6 }}>
              proj = (u·v / v·v) × v = ({dotVal.toFixed(1)} / {(magV**2).toFixed(1)}) × ({v[0]}, {v[1]}) = <span style={{color:GREEN,fontWeight:"bold"}}>({projVec[0].toFixed(2)}, {projVec[1].toFixed(2)})</span>
            </div>
          </div>
        )}

        {tab === "cosine" && (
          <div>
            <Stat label="Cosine Similarity" value={cosVal.toFixed(4)} color={cosVal > 0.5 ? GREEN : cosVal < -0.5 ? PINK : GOLD}/>
            <Stat label="Angle θ" value={angle.toFixed(1)} unit="°"/>
            <Stat label="Interpretation"
              value={cosVal > 0.8 ? "Very similar" : cosVal > 0.5 ? "Somewhat similar" :
                     cosVal > -0.5 ? "Unrelated" : "Dissimilar"}
              color={cosVal > 0.5 ? GREEN : cosVal < -0.5 ? PINK : GOLD}/>
            <div style={{ marginTop:8, height:8, borderRadius:4, background:"#1a1a2e", overflow:"hidden" }}>
              <div style={{
                height:"100%", borderRadius:4,
                width:`${((cosVal+1)/2)*100}%`,
                background: `linear-gradient(90deg, ${PINK}, ${GOLD}, ${GREEN})`,
                transition:"width 0.15s"
              }}/>
            </div>
            <div style={{ display:"flex", justifyContent:"space-between", fontSize:10, color:"#555", marginTop:2 }}>
              <span>-1 (opposite)</span><span>0</span><span>+1 (identical)</span>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

// ─── Root ───────────────────────────────────────────────────
export default function App() {
  return (
    <div style={{
      minHeight:"100vh", background:"#0a0a14", display:"flex",
      alignItems:"center", justifyContent:"center", padding:20, fontFamily:"system-ui, sans-serif"
    }}>
      <DotProductExplorer/>
    </div>
  );
}
