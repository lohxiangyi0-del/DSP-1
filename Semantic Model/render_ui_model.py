from __future__ import annotations

import json
from pathlib import Path

MODEL_DATA = {
    "tabs": [
        "Gemini Semantic Layer",
        "Relationship Map - LIVE",
        "Schema: Telecom Churn v3",
        "Semantic Metrics",
    ],
    "url": "Gemini Semantic Model Explorer & Relationship Map",
    "title": "Gemini Semantic Model",
    "badge": "LIVE",
    "subtitle": "Telco_Analytics_V3 / semantic_model",
    "schema": "Star & Snowflake Layer",
    "entities_summary": "Entities: 12 (6 Dimensions, 6 Facts)",
    "footer_left": "Hover over any table to view metric definitions · Built with Gemini Semantic Intelligence",
    "footer_right": "TELCO CHURN SEMANTIC MODEL v3",
    "assistant_title": "Gemini Semantic Assistant",
    "assistant_body": "Validating star schema integrity. 12 tables mapped. Central hub: fact_subscription_snapshot. Conformed dimensions: 5.",
    "nodes": [
        {
            "id": "dim_geography",
            "role": "Dimension",
            "kind": "dim",
            "x": 205,
            "y": 385,
            "cols": [
                ("geo_id", "text", "PK", ""),
                ("state", "text", "", ""),
                ("region", "text", "", ""),
                ("area_type", "text", "", ""),
            ],
        },
        {
            "id": "dim_subscriber",
            "role": "Dimension",
            "kind": "dim",
            "x": 345,
            "y": 175,
            "cols": [
                ("subscriber_id", "text", "PK", ""),
                ("age_band", "text", "", ""),
                ("gender", "text", "", ""),
                ("income_band", "text", "", ""),
                ("has_dependents", "text", "", ""),
                ("acquisition_channel", "text", "", ""),
                ("join_date", "date", "", ""),
                ("geo_id", "text", "FK", "→ dim_geography"),
                ("payment_method", "text", "", ""),
                ("paperless_billing", "text", "", ""),
                ("phone_service", "text", "", ""),
            ],
        },
        {
            "id": "dim_date",
            "role": "Dimension",
            "kind": "dim",
            "x": 345,
            "y": 485,
            "cols": [
                ("snapshot_month", "date", "PK", ""),
                ("year", "int", "", ""),
                ("quarter", "int", "", ""),
                ("month_num", "int", "", ""),
                ("month_name", "text", "", ""),
                ("year_month", "text", "", ""),
                ("data_split", "text", "", ""),
                ("is_labeled_month", "bool", "", ""),
                ("festive_event", "text", "", ""),
                ("is_monsoon_season", "bool", "", ""),
            ],
        },
        {
            "id": "fact_billing",
            "role": "Fact Table",
            "kind": "fact",
            "x": 575,
            "y": 95,
            "cols": [
                ("snapshot_id", "text", "PK", ""),
                ("monthly_charge_rm", "decimal", "", ""),
                ("charge_change_vs_3m_ago_rm", "decimal", "", ""),
                ("discount_rm", "decimal", "", ""),
                ("arpu_rm", "decimal", "", ""),
                ("total_charges_rm", "decimal", "", ""),
                ("late_payment_flag", "int", "", ""),
                ("days_late", "int", "", ""),
            ],
        },
        {
            "id": "fact_subscription_snapshot",
            "role": "Fact Table",
            "kind": "hub",
            "x": 565,
            "y": 315,
            "cols": [
                ("snapshot_id", "text", "PK", ""),
                ("subscriber_id", "text", "FK", "text → dim_subscriber"),
                ("snapshot_month", "date", "FK", "date → dim_date"),
                ("plan_id", "text", "FK", "text → dim_plan"),
                ("subscriber_segment", "text", "FK", "text → dim_segment"),
                ("tenure_months", "int", "", ""),
                ("months_to_contract_end", "int", "", ""),
                ("addon_count", "int", "", ""),
                ("tickets_last_month", "int", "", ""),
                ("tickets_last_3m", "int", "", ""),
                ("late_payments_last_3m", "int", "", ""),
                ("label_available", "bool", "", ""),
                ("churn_next_3m", "bool", "", ""),
            ],
        },
        {
            "id": "fact_usage",
            "role": "Fact Table",
            "kind": "fact",
            "x": 575,
            "y": 605,
            "cols": [
                ("snapshot_id", "text", "PK", ""),
                ("data_usage_gb", "decimal", "", ""),
                ("usage_change_vs_prev_3m", "decimal", "", ""),
                ("voice_minutes", "int", "", ""),
                ("app_logins", "int", "", ""),
                ("streaming_hours", "decimal", "", ""),
            ],
        },
        {
            "id": "dim_plan",
            "role": "Dimension",
            "kind": "dim",
            "x": 865,
            "y": 110,
            "cols": [
                ("plan_id", "text", "PK", ""),
                ("plan_name", "text", "", ""),
                ("internet_service", "text", "", ""),
                ("contract_type", "text", "", ""),
                ("base_price_rm", "decimal", "", ""),
                ("advertised_speed_mbps", "int", "", ""),
                ("contract_term_months", "int", "", ""),
            ],
        },
        {
            "id": "dim_segment",
            "role": "Dimension",
            "kind": "dim",
            "x": 865,
            "y": 295,
            "cols": [
                ("subscriber_segment", "text", "PK", ""),
                ("segment_priority", "int", "", ""),
                ("segment_rule", "text", "", ""),
                ("segment_description", "text", "", ""),
            ],
        },
        {
            "id": "fact_churn_scores",
            "role": "ML Fact Table",
            "kind": "fact",
            "x": 865,
            "y": 425,
            "cols": [
                ("snapshot_id", "text", "PK", ""),
                ("model_version", "text", "", ""),
                ("prediction_horizon_months", "int", "", ""),
                ("churn_probability", "decimal", "", ""),
                ("risk_band", "text", "", ""),
                ("training_period_end", "date", "", ""),
                ("scored_at", "datetime", "", ""),
            ],
        },
        {
            "id": "fact_network",
            "role": "Environmental Fact",
            "kind": "fact",
            "x": 865,
            "y": 605,
            "cols": [
                ("geo_id", "text", "PK", ""),
                ("snapshot_month", "date", "FK", "date"),
                ("avg_speed_mbps", "decimal", "", ""),
                ("latency_ms", "decimal", "", ""),
                ("dropped_session_pct", "decimal", "", ""),
                ("outage_hours", "decimal", "", ""),
                ("competitor_promo_index", "decimal", "", ""),
            ],
        },
        {
            "id": "fact_churn_event",
            "role": "Outcome Fact Table",
            "kind": "fact",
            "x": 1105,
            "y": 425,
            "cols": [
                ("churn_event_id", "text", "PK", ""),
                ("subscriber_id", "text", "FK", ""),
                ("churn_month", "date", "", ""),
                ("churn_reason", "text", "", ""),
                ("last_snapshot_id", "text", "FK", ""),
            ],
        },
    ],
    "edges": [
        {"src": "dim_geography", "dst": "dim_subscriber", "fromSide": "right", "toSide": "left", "fromY": 0.42, "toY": 0.72, "kind": "dim", "arrow": True},
        {"src": "dim_subscriber", "dst": "fact_subscription_snapshot", "fromSide": "right", "toSide": "left", "fromY": 0.28, "toY": 0.24, "kind": "dim", "arrow": True},
        {"src": "dim_subscriber", "dst": "fact_subscription_snapshot", "fromSide": "right", "toSide": "left", "fromY": 0.72, "toY": 0.34, "kind": "dim", "arrow": False},
        {"src": "dim_date", "dst": "fact_subscription_snapshot", "fromSide": "right", "toSide": "left", "fromY": 0.55, "toY": 0.46, "kind": "dim", "arrow": True},
        {"src": "fact_subscription_snapshot", "dst": "fact_billing", "fromSide": "top", "toSide": "bottom", "fromX": 0.5, "toX": 0.5, "kind": "hub", "arrow": True},
        {"src": "fact_subscription_snapshot", "dst": "fact_usage", "fromSide": "bottom", "toSide": "top", "fromX": 0.5, "toX": 0.5, "kind": "hub", "arrow": True},
        {"src": "fact_subscription_snapshot", "dst": "dim_plan", "fromSide": "right", "toSide": "left", "fromY": 0.22, "toY": 0.32, "kind": "dim", "arrow": True},
        {"src": "fact_subscription_snapshot", "dst": "dim_segment", "fromSide": "right", "toSide": "left", "fromY": 0.36, "toY": 0.48, "kind": "dim", "arrow": True},
        {"src": "fact_subscription_snapshot", "dst": "fact_churn_scores", "fromSide": "right", "toSide": "left", "fromY": 0.55, "toY": 0.35, "kind": "hub", "arrow": True},
        {"src": "fact_subscription_snapshot", "dst": "fact_network", "fromSide": "right", "toSide": "left", "fromY": 0.72, "toY": 0.45, "kind": "hub", "arrow": True},
        {"src": "fact_churn_scores", "dst": "fact_churn_event", "fromSide": "right", "toSide": "left", "fromY": 0.42, "toY": 0.42, "kind": "hub", "arrow": True},
    ],
}

HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<title>Gemini Semantic Model Explorer</title>
<style>
  :root {
    --bg: #060a13;
    --chrome: #0a0f1c;
    --panel: #0d1424;
    --card-dim: #0c2238;
    --card-fact: #171836;
    --hub-border: #9333ea;
    --dim-border: #22d3ee;
    --fact-border: #6366f1;
    --text: #e2e8f0;
    --muted: #94a3b8;
  }
  * { box-sizing: border-box; font-family: Inter, Segoe UI, system-ui, sans-serif; }
  body { margin: 0; background: var(--bg); color: var(--text); overflow: hidden; user-select: none; }

  /* Browser chrome */
  .tabstrip {
    height: 32px; display: flex; align-items: flex-end; gap: 4px; padding: 4px 10px 0;
    background: #050810; border-bottom: 1px solid rgba(148,163,184,0.12);
  }
  .tab {
    height: 26px; padding: 0 12px; border-radius: 7px 7px 0 0; font-size: 11px;
    display: flex; align-items: center; gap: 6px; color: var(--muted); background: #0b1120;
    border: 1px solid rgba(148,163,184,0.1); border-bottom: none;
  }
  .tab.active { background: var(--chrome); color: var(--text); border-color: rgba(148,163,184,0.22); }
  .urlbar {
    height: 34px; display: flex; align-items: center; gap: 10px; padding: 0 12px;
    background: var(--chrome); border-bottom: 1px solid rgba(148,163,184,0.14); font-size: 12px;
  }
  .urlbox {
    flex: 1; height: 24px; border-radius: 999px; background: #060b14;
    border: 1px solid rgba(148,163,184,0.16); display: flex; align-items: center; padding: 0 12px; color: #cbd5e1; font-size: 11.5px;
  }

  /* App toolbar */
  .topbar {
    height: 50px; display: flex; align-items: center; gap: 10px; padding: 0 16px;
    background: rgba(10,15,28,0.96); border-bottom: 1px solid rgba(148,163,184,0.14);
  }
  .pill { font-size: 10px; padding: 2px 7px; border-radius: 999px; background: rgba(16,185,129,0.16); color: #34d399; border: 1px solid rgba(16,185,129,0.35); font-weight: 600; }
  .chip { font-size: 11.5px; padding: 5px 10px; border-radius: 6px; background: rgba(30,41,59,0.75); border: 1px solid rgba(148,163,184,0.2); color: var(--text); white-space: nowrap; }
  .chip.primary { background: rgba(79,70,229,0.24); border-color: rgba(129,140,248,0.45); color: #e0e7ff; }
  .search { flex: 1; max-width: 310px; padding: 6px 10px; border-radius: 6px; border: 1px solid rgba(148,163,184,0.22); background: #070d1a; color: var(--text); font-size: 12px; }
  .hint { font-size: 11px; color: var(--muted); white-space: nowrap; }

  .canvas-wrap {
    position: relative; width: 100vw; height: calc(100vh - 144px); overflow: hidden;
    background:
      radial-gradient(circle at 52% 45%, rgba(88,28,135,0.22) 0%, rgba(15,23,42,0.18) 38%, #060a13 75%),
      linear-gradient(rgba(148,163,184,0.03) 1px, transparent 1px),
      linear-gradient(90deg, rgba(148,163,184,0.03) 1px, transparent 1px);
    background-size: 100% 100%, 28px 28px, 28px 28px;
  }
  .stage { position: absolute; left: 0; top: 0; transform-origin: 0 0; }
  svg.wires { position: absolute; left: 0; top: 0; width: 1600px; height: 1100px; pointer-events: none; z-index: 1; }

  .legend {
    position: fixed; left: 16px; top: 130px; width: 168px; padding: 12px; border-radius: 10px;
    background: rgba(13,20,36,0.92); border: 1px solid rgba(148,163,184,0.2); font-size: 11.5px; z-index: 10;
  }
  .legend div { display: flex; align-items: center; gap: 8px; margin-bottom: 7px; color: #cbd5e1; }
  .legend div:last-child { margin-bottom: 0; }
  .assistant {
    position: fixed; right: 16px; top: 130px; width: 238px; padding: 12px; border-radius: 10px;
    background: rgba(13,20,36,0.94); border: 1px solid rgba(139,92,246,0.45); font-size: 11.5px; color: var(--muted); z-index: 10;
  }
  .assistant-hdr { display: flex; justify-content: space-between; align-items: center; color: #c4b5fd; font-weight: 600; margin-bottom: 5px; }
  .close-btn { background: none; border: none; color: var(--muted); cursor: pointer; font-size: 14px; line-height: 1; }

  .node {
    position: absolute; width: 185px; border-radius: 9px; overflow: hidden; z-index: 2;
    background: var(--card-dim); border: 1px solid rgba(34,211,238,0.65);
    box-shadow: 0 10px 26px rgba(0,0,0,0.5); cursor: grab;
  }
  .node.fact { background: var(--card-fact); border-color: rgba(99,102,241,0.65); }
  .node.hub {
    width: 245px; background: #17123a; border: 2px solid #a855f7; z-index: 3;
    box-shadow: 0 0 34px rgba(168,85,247,0.55), 0 14px 34px rgba(0,0,0,0.65);
  }
  .node-hdr { padding: 6px 9px; font-size: 11.5px; font-weight: 600; display: flex; justify-content: space-between; align-items: center; background: rgba(255,255,255,0.06); }
  .node-role { font-size: 9.5px; color: var(--muted); font-weight: 400; }
  .col-row { display: grid; grid-template-columns: 20px 1fr auto; gap: 3px; padding: 1.5px 9px; font-size: 10px; border-top: 1px solid rgba(148,163,184,0.08); }
  .key { color: #fbbf24; font-weight: 700; }
  .type { color: var(--muted); }
  .ref { grid-column: 2 / -1; color: #67e8f9; font-size: 9px; }

  .footer {
    height: 28px; display: flex; justify-content: space-between; align-items: center; padding: 0 16px;
    font-size: 11px; color: var(--muted); background: #080d18; border-top: 1px solid rgba(148,163,184,0.14);
  }
  .dimmed { opacity: 0.2; }
</style>
</head>
<body>
<div class="tabstrip" id="tabstrip"></div>
<div class="urlbar">
  <span>← → ↻</span>
  <div class="urlbox" id="urlbox"></div>
</div>

<div class="topbar">
  <div>
    <div style="display:flex;align-items:center;gap:6px">
      <strong style="font-size:13px">__TITLE__</strong>
      <span class="pill">__BADGE__</span>
    </div>
    <div style="font-size:10px;color:var(--muted)">__SUBTITLE__</div>
  </div>
  <input id="search" class="search" placeholder="Find a dimension, measure, or fact table..." />
  <span class="chip">Schema: __SCHEMA__</span>
  <span class="chip">__ENTITIES__</span>
  <span class="hint">Drag to pan · Scroll to zoom</span>
  <span class="chip">Schema Rules</span>
  <span class="chip primary">✦ Gemini AI Explain Model</span>
  <span class="chip" id="zoomLabel">100%</span>
  <span class="chip" id="resetView" style="cursor:pointer" title="Reset view">⛶</span>
</div>

<div class="legend">
  <div><span style="color:#22d3ee">■</span> Dimension Table</div>
  <div><span style="color:#a855f7">■</span> Fact Table</div>
  <div><span style="color:#fbbf24">🔑</span> Primary Key (PK)</div>
  <div><span style="color:#67e8f9">⇢</span> Foreign Key (FK)</div>
  <div><span style="color:#cbd5e1">+</span> Semantic Relationship</div>
</div>

<div class="assistant" id="assistant">
  <div class="assistant-hdr">
    <span>✦ __ASSISTANT_TITLE__</span>
    <button class="close-btn" id="closeAssistant" title="Dismiss">×</button>
  </div>
  <div>__ASSISTANT_BODY__</div>
</div>

<div class="canvas-wrap" id="wrap">
  <div class="stage" id="stage">
    <svg class="wires" id="wires">
      <defs>
        <marker id="arrow-dim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#22d3ee" />
        </marker>
        <marker id="arrow-hub" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M 0 1.5 L 8.5 5 L 0 8.5 z" fill="#a855f7" />
        </marker>
      </defs>
    </svg>
  </div>
</div>

<div class="footer">
  <span>__FOOTER_LEFT__</span>
  <span>__FOOTER_RIGHT__</span>
</div>

<script>
const DATA = __MODEL_JSON__;

// Tabs & URL bar
const tabstrip = document.getElementById("tabstrip");
DATA.tabs.forEach((t, i) => {
  const div = document.createElement("div");
  div.className = "tab" + (i === 1 ? " active" : "");
  div.textContent = t;
  tabstrip.appendChild(div);
});
document.getElementById("urlbox").textContent = DATA.url;
document.getElementById("closeAssistant").addEventListener("click", () => {
  document.getElementById("assistant").style.display = "none";
});

const stage = document.getElementById("stage");
const wires = document.getElementById("wires");
const defsHtml = wires.querySelector("defs").outerHTML;
const nodeEls = {};

for (const n of DATA.nodes) {
  const el = document.createElement("div");
  el.className = `node ${n.kind}`;
  el.style.left = n.x + "px";
  el.style.top = n.y + "px";
  el.dataset.id = n.id;

  const colsHtml = n.cols.map(([name, dtype, key, ref]) => `
    <div class="col-row">
      <span class="key">${key}</span>
      <span>${name}</span>
      <span class="type">${dtype}</span>
      ${ref ? `<span class="ref">${ref}</span>` : ""}
    </div>
  `).join("");

  el.innerHTML = `<div class="node-hdr"><span>${n.id}</span><span class="node-role">${n.role}</span></div>${colsHtml}`;
  stage.appendChild(el);
  nodeEls[n.id] = el;

  let dragging = false, sx = 0, sy = 0, ox = 0, oy = 0;
  el.addEventListener("mousedown", e => {
    dragging = true; sx = e.clientX; sy = e.clientY; ox = n.x; oy = n.y; e.stopPropagation();
  });
  window.addEventListener("mousemove", e => {
    if (!dragging) return;
    n.x = ox + (e.clientX - sx) / scale;
    n.y = oy + (e.clientY - sy) / scale;
    el.style.left = n.x + "px";
    el.style.top = n.y + "px";
    drawWires();
  });
  window.addEventListener("mouseup", () => dragging = false);
}

function anchorPoint(node, el, side, fracX = 0.5, fracY = 0.5) {
  const w = el.offsetWidth;
  const h = el.offsetHeight;
  if (side === "left") return [node.x, node.y + h * fracY];
  if (side === "right") return [node.x + w, node.y + h * fracY];
  if (side === "top") return [node.x + w * fracX, node.y];
  return [node.x + w * fracX, node.y + h];
}

function roundedElbowPath(x1, y1, x2, y2, fromSide, toSide, r = 14) {
  if (fromSide === "bottom" && toSide === "top") {
    const my = (y1 + y2) / 2;
    return `M ${x1} ${y1} L ${x1} ${my} L ${x2} ${my} L ${x2} ${y2}`;
  }
  if (fromSide === "top" && toSide === "bottom") {
    const my = (y1 + y2) / 2;
    return `M ${x1} ${y1} L ${x1} ${my} L ${x2} ${my} L ${x2} ${y2}`;
  }
  const dx = x2 - x1;
  const dy = y2 - y1;
  const mx = x1 + dx * 0.52;
  const rad = Math.min(r, Math.abs(mx - x1), Math.abs(dy) / 2 || r);
  const dirY = dy >= 0 ? 1 : -1;

  if (Math.abs(dy) < 4) {
    return `M ${x1} ${y1} L ${x2} ${y2}`;
  }
  return [
    `M ${x1} ${y1}`,
    `L ${mx - rad} ${y1}`,
    `Q ${mx} ${y1} ${mx} ${y1 + rad * dirY}`,
    `L ${mx} ${y2 - rad * dirY}`,
    `Q ${mx} ${y2} ${mx + rad} ${y2}`,
    `L ${x2} ${y2}`,
  ].join(" ");
}

function drawWires() {
  wires.innerHTML = defsHtml;
  for (const e of DATA.edges) {
    const a = DATA.nodes.find(x => x.id === e.src);
    const b = DATA.nodes.find(x => x.id === e.dst);
    const ea = nodeEls[e.src], eb = nodeEls[e.dst];
    if (!a || !b || !ea || !eb) continue;

    const [x1, y1] = anchorPoint(a, ea, e.fromSide, e.fromX ?? 0.5, e.fromY ?? 0.5);
    const [x2, y2] = anchorPoint(b, eb, e.toSide, e.toX ?? 0.5, e.toY ?? 0.5);
    const color = e.kind === "hub" ? "#a855f7" : "#22d3ee";
    const marker = e.kind === "hub" ? "url(#arrow-hub)" : "url(#arrow-dim)";

    const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
    path.setAttribute("d", roundedElbowPath(x1, y1, x2, y2, e.fromSide, e.toSide));
    path.setAttribute("fill", "none");
    path.setAttribute("stroke", color);
    path.setAttribute("stroke-width", e.kind === "hub" ? "2.2" : "1.8");
    path.setAttribute("opacity", "0.85");
    if (e.arrow) path.setAttribute("marker-end", marker);
    wires.appendChild(path);

    for (const [cx, cy] of [[x1, y1], [x2, y2]]) {
      const dot = document.createElementNS("http://www.w3.org/2000/svg", "circle");
      dot.setAttribute("cx", cx);
      dot.setAttribute("cy", cy);
      dot.setAttribute("r", "3.2");
      dot.setAttribute("fill", color);
      wires.appendChild(dot);
    }
  }
}

let scale = 0.92, panX = 10, panY = 10;
function applyTransform() {
  stage.style.transform = `translate(${panX}px, ${panY}px) scale(${scale})`;
  document.getElementById("zoomLabel").textContent = Math.round(scale * 100) + "%";
}
applyTransform();
drawWires();

document.getElementById("resetView").addEventListener("click", () => {
  scale = 0.92; panX = 10; panY = 10; applyTransform();
});

const wrap = document.getElementById("wrap");
let panning = false, px = 0, py = 0;
wrap.addEventListener("mousedown", e => { panning = true; px = e.clientX - panX; py = e.clientY - panY; });
window.addEventListener("mousemove", e => { if (panning) { panX = e.clientX - px; panY = e.clientY - py; applyTransform(); } });
window.addEventListener("mouseup", () => panning = false);
wrap.addEventListener("wheel", e => {
  e.preventDefault();
  scale = Math.min(1.6, Math.max(0.45, scale + (e.deltaY < 0 ? 0.08 : -0.08)));
  applyTransform();
}, { passive: false });

document.getElementById("search").addEventListener("input", e => {
  const q = e.target.value.trim().toLowerCase();
  for (const [id, el] of Object.entries(nodeEls)) {
    el.classList.toggle("dimmed", Boolean(q) && !id.toLowerCase().includes(q));
  }
});
</script>
</body>
</html>
"""

def main() -> None:
    out_dir = Path("semantic_exports")
    out_dir.mkdir(parents=True, exist_ok=True)
    html = (
        HTML_TEMPLATE
        .replace("__TITLE__", MODEL_DATA["title"])
        .replace("__BADGE__", MODEL_DATA["badge"])
        .replace("__SUBTITLE__", MODEL_DATA["subtitle"])
        .replace("__SCHEMA__", MODEL_DATA["schema"])
        .replace("__ENTITIES__", MODEL_DATA["entities_summary"])
        .replace("__ASSISTANT_TITLE__", MODEL_DATA["assistant_title"])
        .replace("__ASSISTANT_BODY__", MODEL_DATA["assistant_body"])
        .replace("__FOOTER_LEFT__", MODEL_DATA["footer_left"])
        .replace("__FOOTER_RIGHT__", MODEL_DATA["footer_right"])
        .replace("__MODEL_JSON__", json.dumps(MODEL_DATA))
    )
    out_file = out_dir / "semantic_model_ui.html"
    out_file.write_text(html, encoding="utf-8")
    print(f"Wrote {out_file}")

if __name__ == "__main__":
    main()