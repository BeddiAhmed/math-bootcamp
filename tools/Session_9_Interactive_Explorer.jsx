import { useState, useMemo } from "react";

const CYAN = "#00d4ff";
const ORANGE = "#ff6b35";
const GREEN = "#00e676";
const PINK = "#ff4081";
const GOLD = "#ffd740";
const PURPLE = "#b388ff";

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

// Simple rank computation via Gaussian elimination
function computeRank(M) {
  const m = M.length, n = M[0].length;
  const R = M.map(r => [...r]);
  let pivots = 0, row = 0;
  for (let col = 0; col < n && row < m; col++) {
    let maxR = row;
    for (let r = row + 1; r < m; r++) if (Math.abs(R[r][col]) > Math.abs(R[maxR][col])) maxR = r;
    if (Math.abs(R[maxR][col]) < 1e-10) continue;
    [R[row], R[maxR]] = [R[maxR], R[row]];
    for (let r = row + 1; r < m; r++) {
      const f = R[r][col] / R[row][col];
      for (let j = col; j < n; j++) R[r][j] -= f * R[row][j];
    }
    pivots++; row++;
  }
  return pivots;
}

// Simple 2D SVD-like projection (power iteration for top 2 directions)
function project2D(data) {
  const m = data.length, n = data[0].length;
  // Center
  const mean = Array(n).fill(0);
  data.forEach(r => r.forEach((v, j) => mean[j] += v / m));
  const C = data.map(r => r.map((v, j) => v - mean[j]));
  // Compute C^T C
  const CTC = Array(n).fill(null).map(() => Array(n).fill(0));
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++)
    for (let k = 0; k < m; k++) CTC[i][j] += C[k][i] * C[k][j];
  // Power iteration for top eigenvector
  let v1 = Array(n).fill(0).map(() => Math.random());
  for (let iter = 0; iter < 50; iter++) {
    const nv = Array(n).fill(0);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) nv[i] += CTC[i][j] * v1[j];
    const norm = Math.sqrt(nv.reduce((s, x) => s + x * x, 0));
    v1 = nv.map(x => x / (norm || 1));
  }
  // Deflate and get v2
  const CTC2 = CTC.map(r => [...r]);
  const lambda1 = v1.reduce((s, x, i) => {
    let dot = 0; for (let j = 0; j < n; j++) dot += CTC[i][j] * v1[j];
    return s + x * dot;
  }, 0);
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) CTC2[i][j] -= lambda1 * v1[i] * v1[j];
  let v2 = Array(n).fill(0).map(() => Math.random());
  for (let iter = 0; iter < 50; iter++) {
    const nv = Array(n).fill(0);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) nv[i] += CTC2[i][j] * v2[j];
    const norm = Math.sqrt(nv.reduce((s, x) => s + x * x, 0));
    v2 = nv.map(x => x / (norm || 1));
  }
  // Project
  return C.map(row => [row.reduce((s, x, j) => s + x * v1[j], 0), row.reduce((s, x, j) => s + x * v2[j], 0)]);
}

// ─── FIFA Player Explorer ───────────────────────────────
function FIFAExplorer() {
  const playersData = [
    { name: "Mbappé", stats: [8, 3, 25, 12, 4, 2], type: "ATT" },
    { name: "Messi", stats: [7, 3, 18, 18, 3, 3], type: "ATT" },
    { name: "Griezmann", stats: [1, 4, 8, 16, 12, 10], type: "MID" },
    { name: "Modric", stats: [1, 2, 10, 22, 15, 14], type: "MID" },
    { name: "Gvardiol", stats: [0, 1, 3, 5, 22, 18], type: "DEF" },
    { name: "Hakimi", stats: [1, 2, 5, 8, 18, 15], type: "DEF" },
    { name: "Álvarez", stats: [4, 2, 14, 10, 8, 6], type: "ATT" },
    { name: "Brozovic", stats: [0, 1, 4, 20, 16, 12], type: "MID" },
  ];

  const statNames = ["Goals", "Assists", "Shots", "KeyPass", "Tackles", "Intercept"];
  const [selected, setSelected] = useState(playersData.map(() => true));

  const toggle = (idx) => {
    const next = [...selected];
    next[idx] = !next[idx];
    setSelected(next);
  };

  const activeData = playersData.filter((_, i) => selected[i]);
  const matrix = activeData.map(p => p.stats);
  const rank = matrix.length > 0 ? computeRank(matrix) : 0;
  const nullity = matrix.length > 0 ? matrix[0].length - rank : 0;

  const projected = matrix.length >= 2 ? project2D(matrix) : matrix.map(() => [0, 0]);

  const typeColor = { ATT: CYAN, MID: GREEN, DEF: ORANGE };

  // Scale for projection plot
  const W = 370, H = 260;
  const allX = projected.map(p => p[0]);
  const allY = projected.map(p => p[1]);
  const rangeX = Math.max(1, Math.max(...allX.map(Math.abs)));
  const rangeY = Math.max(1, Math.max(...allY.map(Math.abs)));
  const sc = Math.min((W/2 - 40) / rangeX, (H/2 - 30) / rangeY);

  return (
    <div>
      <div style={{ fontSize: 11, color: "#888", marginBottom: 6 }}>Toggle players to see how rank changes:</div>
      <div style={{ display: "flex", flexWrap: "wrap", gap: 4, marginBottom: 8 }}>
        {playersData.map((p, i) => (
          <button key={i} onClick={() => toggle(i)} style={{
            padding: "4px 10px", borderRadius: 6, cursor: "pointer", fontSize: 11,
            background: selected[i] ? `${typeColor[p.type]}22` : "#111827",
            border: `1px solid ${selected[i] ? typeColor[p.type] : "#333"}`,
            color: selected[i] ? typeColor[p.type] : "#555",
            fontWeight: selected[i] ? 700 : 400
          }}>
            {p.name}
          </button>
        ))}
      </div>

      <Stat label="Active players" value={`${activeData.length}`}/>
      <Stat label="Stats" value={`${statNames.length}`}/>
      <Stat label="Rank" value={`${rank}`} color={rank === Math.min(activeData.length, statNames.length) ? GREEN : GOLD}/>
      <Stat label="Nullity" value={`${nullity}`} color={nullity === 0 ? GREEN : PINK}/>
      <Stat label="Independent dimensions" value={`${rank} / ${statNames.length}`} color={CYAN}/>
      <Stat label="Redundant stats" value={`${nullity}`} color={nullity > 0 ? PINK : GREEN}/>

      {activeData.length >= 2 && (
        <svg width={W} height={H} style={{ display: "block", background: "#0a0a14", borderRadius: 8, marginTop: 8 }}>
          <line x1={0} y1={H/2} x2={W} y2={H/2} stroke="#333" strokeWidth={0.5}/>
          <line x1={W/2} y1={0} x2={W/2} y2={H} stroke="#333" strokeWidth={0.5}/>
          {projected.map((pt, i) => {
            const sx = W/2 + pt[0] * sc;
            const sy = H/2 - pt[1] * sc;
            const col = typeColor[activeData[i].type];
            return (
              <g key={i}>
                <circle cx={sx} cy={sy} r={7} fill={col} fillOpacity={0.4} stroke={col} strokeWidth={1.5}/>
                <text x={sx + 10} y={sy + 4} fill={col} fontSize={10} fontWeight="bold">{activeData[i].name}</text>
              </g>
            );
          })}
          <text x={W/2} y={H - 4} fill="#555" fontSize={10} textAnchor="middle">PC1 (attacking)</text>
          <text x={6} y={H/2 - 6} fill="#555" fontSize={10} transform={`rotate(-90, 6, ${H/2})`}>PC2</text>
        </svg>
      )}

      <div style={{ marginTop: 6, padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888" }}>
        Remove players to see rank drop. Remove stats-similar players (e.g., keep only Mbappé from attackers) and watch how the projection clusters change.
      </div>
    </div>
  );
}

// ─── Rank Analyzer ──────────────────────────────────────
function RankAnalyzer() {
  const [rows, setRows] = useState([[1, 0, 2], [0, 1, 1], [1, 1, 3]]);

  const setEntry = (i, j, val) => {
    const next = rows.map(r => [...r]);
    next[i][j] = val;
    setRows(next);
  };

  const m = rows.length, n = rows[0].length;
  const rank = computeRank(rows);
  const nullity = n - rank;
  const fullRank = rank === Math.min(m, n);

  return (
    <div>
      <div style={{ fontSize: 11, color: "#888", marginBottom: 6 }}>Edit the matrix:</div>
      <div style={{ display: "flex", flexDirection: "column", gap: 3, marginBottom: 10 }}>
        {rows.map((row, i) => (
          <div key={i} style={{ display: "flex", gap: 3 }}>
            {row.map((v, j) => (
              <input key={j} type="number" step="1" value={v}
                onChange={e => setEntry(i, j, Number(e.target.value) || 0)}
                style={{
                  width: 48, padding: "5px 4px", textAlign: "center",
                  background: "#111827", border: "1px solid #333",
                  borderRadius: 4, color: CYAN, fontSize: 13, fontFamily: "monospace", outline: "none"
                }}/>
            ))}
          </div>
        ))}
      </div>

      <div style={{ display: "flex", gap: 4, marginBottom: 10 }}>
        <button onClick={() => setRows([...rows, Array(n).fill(0)])} style={{
          padding: "4px 10px", background: "#111827", border: "1px solid #333",
          borderRadius: 4, color: "#888", fontSize: 11, cursor: "pointer"
        }}>+ Row</button>
        <button onClick={() => rows.length > 1 && setRows(rows.slice(0, -1))} style={{
          padding: "4px 10px", background: "#111827", border: "1px solid #333",
          borderRadius: 4, color: "#888", fontSize: 11, cursor: "pointer"
        }}>− Row</button>
        <button onClick={() => setRows(rows.map(r => [...r, 0]))} style={{
          padding: "4px 10px", background: "#111827", border: "1px solid #333",
          borderRadius: 4, color: "#888", fontSize: 11, cursor: "pointer"
        }}>+ Col</button>
        <button onClick={() => n > 1 && setRows(rows.map(r => r.slice(0, -1)))} style={{
          padding: "4px 10px", background: "#111827", border: "1px solid #333",
          borderRadius: 4, color: "#888", fontSize: 11, cursor: "pointer"
        }}>− Col</button>
      </div>

      <Stat label="Size" value={`${m} × ${n}`}/>
      <Stat label="Rank" value={`${rank}`} color={fullRank ? GREEN : GOLD}/>
      <Stat label="Nullity" value={`${nullity}`} color={nullity === 0 ? GREEN : PINK}/>
      <Stat label="Rank + Nullity" value={`${rank} + ${nullity} = ${n}`} color={GREEN}/>
      <Stat label="Full rank?" value={fullRank ? "Yes" : "No (rank-deficient)"} color={fullRank ? GREEN : PINK}/>
      <Stat label="Column space dim" value={`${rank} (in R^${m})`}/>
      <Stat label="Row space dim" value={`${rank} (in R^${n})`}/>

      <div style={{ marginTop: 6, padding: 8, background: "#111827", borderRadius: 6, fontSize: 11, color: "#888" }}>
        {fullRank
          ? `All ${rank} columns are independent. No redundancy.`
          : `${n - rank} column${n-rank>1?"s are":" is"} redundant (linear combo of others).`}
      </div>
    </div>
  );
}

// ─── Root ─────────────────────────────────────────────────
export default function App() {
  const [tab, setTab] = useState("fifa");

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
            ⚽ Rank & Subspace Explorer
          </h2>
          <p style={{ margin: "3px 0 0", color: "#555", fontSize: 11 }}>Session 9 — Column Space, Rank, FIFA Analytics</p>
        </div>

        <div style={{ display: "flex", gap: 2, padding: "6px 16px", borderBottom: "1px solid #1a1a2e" }}>
          <TabBtn active={tab === "fifa"} onClick={() => setTab("fifa")}>⚽ FIFA</TabBtn>
          <TabBtn active={tab === "rank"} onClick={() => setTab("rank")}>Rank Analyzer</TabBtn>
        </div>

        <div style={{ padding: "8px 20px 16px" }}>
          {tab === "fifa" && <FIFAExplorer/>}
          {tab === "rank" && <RankAnalyzer/>}
        </div>
      </div>
    </div>
  );
}
