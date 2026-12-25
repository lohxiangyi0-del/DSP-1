import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Gemini Agentic GenBI",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
        #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
            display: none !important;
        }
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        iframe {
            display: block;
            border: none;
            width: 100vw !important;
            height: 100vh !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

html_code = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  :root {
    --stage-w: 1440px;
    --stage-h: 820px;
    --bg-shell: #060a14;
    --bg-left: #0b1122;
    --bg-card: #121b33;
    --bg-chat: #0c1428;
    --border: rgba(125, 152, 219, 0.25);
    --text: #f1f5f9;
    --muted: #94a3b8;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100vw;
    height: 100vh;
    overflow: hidden;
    background: var(--bg-shell);
    color: var(--text);
    font-family: Inter, system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
    display: flex;
    align-items: center;
    justify-content: center;
  }
  .viewport-wrap {
    width: 100vw;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
  }
  .stage {
    width: var(--stage-w);
    height: var(--stage-h);
    display: grid;
    grid-template-columns: 1020px 420px;
    transform-origin: center center;
    border: 1px solid var(--border);
    border-radius: 6px;
    overflow: hidden;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.65);
  }

  /* Left Dashboard Pane */
  .left {
    background: radial-gradient(circle at 18% 0%, #192954 0%, var(--bg-left) 58%);
    padding: 12px 14px;
    display: flex;
    flex-direction: column;
    gap: 9px;
    border-right: 1px solid var(--border);
    overflow: hidden;
  }
  .header {
    display: flex;
    align-items: center;
    gap: 11px;
  }
  .title {
    font-size: 19px;
    font-weight: 700;
    line-height: 1.15;
    color: #f8fafc;
  }
  .sub-row {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-top: 2px;
    font-size: 9.5px;
    letter-spacing: 0.06em;
    color: var(--muted);
  }
  .sub-divider {
    width: 1px;
    height: 11px;
    background: rgba(148, 163, 184, 0.35);
  }
  .sub-ws {
    letter-spacing: 0;
    font-size: 10.5px;
    color: #cbd5e1;
  }

  .trace {
    background: rgba(20, 31, 61, 0.92);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 6px 11px;
    font-size: 10.5px;
    color: #cbd5e1;
    display: flex;
    align-items: center;
    gap: 8px;
    white-space: nowrap;
  }
  .trace .lbl {
    background: rgba(99, 102, 241, 0.25);
    color: #c7d2fe;
    padding: 2px 7px;
    border-radius: 5px;
    font-weight: 600;
  }
  .trace .sep { color: #64748b; }
  .trace .act { color: #93c5fd; font-weight: 600; }

  .kpis {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 9px;
  }
  .kpi {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 9px 11px;
    min-height: 82px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .kpi-t { font-size: 10px; color: #cbd5e1; }
  .kpi-mid { display: flex; align-items: center; gap: 7px; margin-top: 3px; }
  .kpi-v { font-size: 20px; font-weight: 700; color: #f8fafc; line-height: 1.1; }
  .badge-g {
    font-size: 9px;
    color: #4ade80;
    background: rgba(34, 197, 94, 0.16);
    border: 1px solid rgba(74, 222, 128, 0.35);
    padding: 1px 6px;
    border-radius: 999px;
    font-weight: 600;
  }
  .badge-b {
    font-size: 8.5px;
    color: #93c5fd;
    background: rgba(59, 130, 246, 0.2);
    border: 1px solid rgba(96, 165, 250, 0.35);
    padding: 1px 6px;
    border-radius: 999px;
    font-weight: 600;
  }
  .kpi-m { font-size: 9px; color: var(--muted); display: flex; align-items: center; gap: 5px; margin-top: 3px; }
  .kpi-m .r { color: #f87171; font-weight: 600; }
  .prog-track {
    flex: 1;
    height: 4px;
    border-radius: 999px;
    background: rgba(148, 163, 184, 0.22);
    overflow: hidden;
    display: flex;
  }
  .prog-r { width: 55%; background: #ef4444; }
  .prog-a { width: 22%; background: #f59e0b; }
  .prog-p { width: 23%; background: #a855f7; }

  .mid {
    display: grid;
    grid-template-columns: 1.46fr 1fr;
    gap: 9px;
    height: 242px;
  }
  .card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 9px 11px;
    display: flex;
    flex-direction: column;
    min-height: 0;
  }
  .ct { font-size: 12.5px; font-weight: 700; color: #f8fafc; }
  .cs { font-size: 9.5px; color: var(--muted); margin-bottom: 3px; }

  .low {
    display: grid;
    grid-template-columns: 1.24fr 1fr;
    gap: 9px;
    height: 192px;
  }
  .sim-body {
    display: grid;
    grid-template-columns: 1.02fr 1fr;
    gap: 11px;
    align-items: center;
    flex: 1;
    min-height: 0;
    padding-top: 3px;
  }
  .sliders {
    display: flex;
    flex-direction: column;
    justify-content: space-around;
    height: 100%;
    padding-right: 4px;
  }
  .s-item label {
    display: flex;
    justify-content: space-between;
    font-size: 10.5px;
    color: #e2e8f0;
    margin-bottom: 2px;
  }
  .s-item input { width: 100%; accent-color: #6366f1; cursor: pointer; }
  .bars {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 9px;
    height: 100%;
    align-items: end;
    padding-top: 12px;
  }
  .bcol {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 3px;
    height: 100%;
    justify-content: flex-end;
  }
  .bval { font-size: 10px; font-weight: 700; color: #f1f5f9; }
  .bbar { width: 100%; border-radius: 5px 5px 0 0; transition: height 0.2s ease; }
  .blbl { font-size: 8.5px; color: #cbd5e1; text-align: center; line-height: 1.15; }

  .seg-body {
    display: grid;
    grid-template-columns: 1.15fr 0.85fr;
    gap: 8px;
    align-items: center;
    flex: 1;
    min-height: 0;
  }
  .legend {
    display: flex;
    flex-direction: column;
    gap: 6px;
    font-size: 10px;
    color: #e2e8f0;
  }
  .dot {
    display: inline-block;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    margin-right: 6px;
  }

  /* Restored Drill-Down Table */
  .tbl-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 11px;
    flex: 1;
    min-height: 0;
    display: flex;
    flex-direction: column;
  }
  table { width: 100%; border-collapse: collapse; font-size: 10px; margin-top: 4px; }
  th {
    color: var(--muted);
    text-align: left;
    padding: 4px 6px;
    border-bottom: 1px solid var(--border);
    font-weight: 600;
  }
  td {
    padding: 5px 6px;
    border-bottom: 1px solid rgba(148, 163, 184, 0.12);
    color: #e2e8f0;
  }
  .hi { color: #fb7185; font-weight: 700; }
  .act-btn {
    background: #1d2942;
    color: #e2e8f0;
    border: 1px solid rgba(148, 163, 184, 0.35);
    border-radius: 4px;
    padding: 2px 8px;
    font-size: 9px;
    cursor: pointer;
  }
  .act-btn:hover { background: #4f46e5; border-color: #818cf8; }

  /* Right Chatbot Pane */
  .right {
    background: var(--bg-chat);
    display: flex;
    flex-direction: column;
    height: 100%;
    overflow: hidden;
  }
  .chat-h {
    padding: 11px 12px;
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
  }
  .chat-t {
    font-size: 14px;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 6px;
  }
  .chat-s {
    font-size: 9px;
    color: var(--muted);
    margin-top: 3px;
    display: flex;
    gap: 6px;
    align-items: center;
  }
  .pill {
    background: rgba(34, 197, 94, 0.16);
    color: #4ade80;
    padding: 1px 6px;
    border-radius: 999px;
    font-size: 8.5px;
    font-weight: 600;
  }
  .win-ctrls { display: flex; align-items: center; gap: 4px; }
  .win-btn {
    background: transparent;
    color: #94a3b8;
    border: none;
    font-size: 11px;
    padding: 1px 4px;
    cursor: pointer;
  }
  .clr {
    background: #16203d;
    color: #cbd5e1;
    border: 1px solid var(--border);
    border-radius: 5px;
    padding: 3px 8px;
    font-size: 9px;
    cursor: pointer;
  }
  .chat-b {
    flex: 1;
    overflow-y: auto;
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 9px;
  }
  .bubble {
    background: rgba(23, 35, 68, 0.8);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 9px 11px;
    font-size: 10.2px;
    line-height: 1.44;
  }
  .meta {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 9.5px;
    font-weight: 700;
    color: #c7d2fe;
    margin-bottom: 4px;
    gap: 5px;
  }
  .meta-left { display: flex; align-items: center; gap: 5px; }
  .avatar {
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: #334155;
    color: #f8fafc;
    font-size: 8.5px;
    display: inline-grid;
    place-items: center;
    font-weight: 700;
  }
  .tm { color: var(--muted); font-weight: 400; font-size: 8.5px; }
  .chain { list-style: none; display: flex; flex-direction: column; gap: 2.5px; color: #cbd5e1; font-size: 9.5px; }
  .chips { display: grid; grid-template-columns: 1fr 1fr; gap: 5px; margin-top: 8px; }
  .chip {
    background: #141f3d;
    border: 1px solid var(--border);
    color: #e2e8f0;
    border-radius: 6px;
    padding: 5px 7px;
    font-size: 9px;
    text-align: left;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 4px;
  }
  .chip:hover { border-color: #818cf8; background: #1c2b54; }
  .chat-f {
    padding: 9px 10px;
    border-top: 1px solid var(--border);
    background: #090f20;
    display: flex;
    gap: 6px;
    align-items: center;
  }
  .tool-ico { color: #94a3b8; font-size: 11px; padding: 0 2px; user-select: none; }
  .inp {
    flex: 1;
    background: #121c38;
    border: 1px solid rgba(129, 140, 248, 0.5);
    border-radius: 6px;
    padding: 7px 9px;
    color: #f8fafc;
    font-size: 9.5px;
    outline: none;
  }
  .send {
    background: linear-gradient(135deg, #4f46e5, #6366f1);
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 7px 12px;
    font-size: 9.5px;
    font-weight: 700;
    cursor: pointer;
  }
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute;">
  <defs>
    <linearGradient id="geminiStarGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4e88ff"/>
      <stop offset="52%" stop-color="#9b72cb"/>
      <stop offset="100%" stop-color="#d96570"/>
    </linearGradient>
  </defs>
</svg>

<div class="viewport-wrap">
  <div class="stage" id="stage">
    <div class="left">
      <div class="header">
        <svg width="30" height="30" viewBox="0 0 24 24" fill="none">
          <path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/>
        </svg>
        <div>
          <div class="title">Gemini Agentic GenBI</div>
          <div class="sub-row">
            <span>ENTERPRISE PREDICTIVE ANALYTICS · v4.2</span>
            <span class="sub-divider"></span>
            <span class="sub-ws">Workspace: Subscriber Retention &amp; Risk</span>
          </div>
        </div>
      </div>

      <div class="trace">
        <span class="lbl">Gemini Agentic Trace:</span>
        <span>1. Intent Parser (✓ Done)</span>
        <span class="sep">→</span>
        <span>2. Feature Retrieval (✓ Done)</span>
        <span class="sep">→</span>
        <span>3. Predictive Ensemble &amp; SHAP (✓ Done)</span>
        <span class="sep">→</span>
        <span class="act">4. Prescriptive Simulation (✓ Active)</span>
      </div>

      <div class="kpis">
        <div class="kpi">
          <div class="kpi-t">Total Subscribers (At Risk)</div>
          <div class="kpi-v">142,850</div>
          <div class="kpi-m">
            <span class="r">12,410 High Risk · +2.1%</span>
            <div class="prog-track">
              <div class="prog-r"></div>
              <div class="prog-a"></div>
              <div class="prog-p"></div>
            </div>
          </div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Predicted Churn (90d Forecast)</div>
          <div class="kpi-mid">
            <div class="kpi-v">4.21%</div>
            <span class="badge-g">↓ -18.7%</span>
          </div>
          <div class="kpi-m">vs 5.18% Baseline · -18.7% target</div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Exposed Revenue at Risk</div>
          <div class="kpi-v">$3.84M ARR</div>
          <div class="kpi-m">Avg ARPU: $94.20 · 8.7% Total</div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Gemini Model ROC-AUC</div>
          <div class="kpi-mid">
            <div class="kpi-v">89.4%</div>
            <span class="badge-b">High-accuracy</span>
          </div>
          <div class="kpi-m">Ensemble: LightGBM + Deep Survival</div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Projected Intervention Savings</div>
          <div class="kpi-v">$1.42M Saved</div>
          <div class="kpi-m">Est. ROI: 312% · 1,480 accounts saved</div>
        </div>
      </div>

      <div class="mid">
        <div class="card">
          <div class="ct">Predictive Churn Forecast &amp; Gemini Intervention Scenarios</div>
          <div class="cs">(Q1 2026 – Q4 2026)</div>
          <canvas id="trend" style="width:100%; height:100%; flex:1;"></canvas>
        </div>
        <div class="card">
          <div class="ct">Explainable AI (XAI) · Top Churn Drivers</div>
          <div class="cs">(SHAP Feature Attribution)</div>
          <canvas id="shap" style="width:100%; height:100%; flex:1;"></canvas>
        </div>
      </div>

      <div class="low">
        <div class="card">
          <div class="ct">Prescriptive Retention Simulator</div>
          <div class="sim-body">
            <div class="sliders">
              <div class="s-item">
                <label><span>Outreach Budget: <strong id="bLbl">$45,000</strong></span></label>
                <input id="bSl" type="range" min="15000" max="120000" step="5000" value="45000" oninput="sim()" />
              </div>
              <div class="s-item">
                <label><span>Proactive Incentive: <strong id="iLbl">$15/mo</strong></span></label>
                <input id="iSl" type="range" min="5" max="40" step="5" value="15" oninput="sim()" />
              </div>
              <div class="s-item">
                <label><span>Risk Threshold: <strong id="tLbl">&gt;0.65 SHAP</strong></span></label>
                <input id="tSl" type="range" min="45" max="85" step="5" value="65" oninput="sim()" />
              </div>
            </div>
            <div class="bars">
              <div class="bcol">
                <div class="bval" id="vA">$45,000</div>
                <div class="bbar" id="barA" style="height:56%; background:linear-gradient(180deg,#3b82f6,#1d4ed8);"></div>
                <div class="blbl">Scenario A<br/>Proactive Offer</div>
              </div>
              <div class="bcol">
                <div class="bval" id="vB">$15/mo</div>
                <div class="bbar" id="barB" style="height:70%; background:linear-gradient(180deg,#38bdf8,#0284c7);"></div>
                <div class="blbl">Scenario B<br/>Tech Intervention</div>
              </div>
              <div class="bcol">
                <div class="bval" id="vC">&gt;0.65 SHAP</div>
                <div class="bbar" id="barC" style="height:94%; background:linear-gradient(180deg,#2dd4bf,#6366f1);"></div>
                <div class="blbl">Scenario C<br/>Gemini Hybrid Optimal</div>
              </div>
            </div>
          </div>
        </div>

        <div class="card">
          <div class="ct">Agent Segment Breakdown</div>
          <div class="seg-body">
            <canvas id="donut" width="160" height="150" style="width:160px; height:150px;"></canvas>
            <div class="legend">
              <div><span class="dot" style="background:#3b82f6;"></span>Fiber High-ARPU</div>
              <div><span class="dot" style="background:#22d3ee;"></span>5G Prepaid</div>
              <div><span class="dot" style="background:#818cf8;"></span>Family Bundles</div>
              <div><span class="dot" style="background:#a855f7;"></span>Digital Power Users</div>
            </div>
          </div>
        </div>
      </div>

      <div class="tbl-card">
        <div class="ct">Predictive Drill-Down: High-Risk Cohort Prioritized by Churn Risk</div>
        <table>
          <thead>
            <tr>
              <th>Risk</th><th>Type</th><th>Risk Cohutt</th><th>Feature</th>
              <th>Unit Price</th><th>Cumulation</th><th>Duration</th><th>Details</th><th>Intervene</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>SUB-84021</td><td>Postpaid Fiber</td><td class="hi">88.4%</td><td>Tickets (4) + Latency</td>
              <td>$112.50</td><td>4</td><td>8 mo</td><td>Assign Dedicated Tech + $10 Credit</td>
              <td><button class="act-btn" onclick="act('SUB-84021')">Intervene</button></td>
            </tr>
            <tr>
              <td>SUB-21950</td><td>Postpaid Fiber</td><td class="hi">84.1%</td><td>Contract Expired</td>
              <td>$98.00</td><td>3</td><td>14 mo</td><td>Proactive 12-Mo Renewal Offer</td>
              <td><button class="act-btn" onclick="act('SUB-21950')">Intervene</button></td>
            </tr>
            <tr>
              <td>SUB-74032</td><td>5G Premium</td><td class="hi">81.6%</td><td>Billing Dispute</td>
              <td>$125.00</td><td>5</td><td>5 mo</td><td>Waive Overage Fee + Priority Call</td>
              <td><button class="act-btn" onclick="act('SUB-74032')">Intervene</button></td>
            </tr>
            <tr>
              <td>SUB-61044</td><td>Home Broadband</td><td class="hi">79.2%</td><td>High Network Drops</td>
              <td>$88.00</td><td>2</td><td>19 mo</td><td>Hardware Router Upgrade</td>
              <td><button class="act-btn" onclick="act('SUB-61044')">Intervene</button></td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <div class="right">
      <div class="chat-h">
        <div>
          <div class="chat-t">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none">
              <path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/>
            </svg>
            Gemini for GenBI
          </div>
          <div class="chat-s">
            <span>Agent Active · Gemini 1.5 Pro · Reasoning &amp; Action Mode</span>
            <span class="pill">● Online</span>
          </div>
        </div>
        <div class="win-ctrls">
          <button class="win-btn" title="Minimize">─</button>
          <button class="win-btn" title="Expand">⤢</button>
          <button class="clr" onclick="clrChat()">Clear Chat</button>
          <button class="win-btn" title="Close">✕</button>
        </div>
      </div>

      <div class="chat-b" id="chatB">
        <div class="bubble">
          <div class="meta">
            <span class="meta-left"><span class="avatar">U</span>You</span>
            <span class="tm">10:24 AM</span>
          </div>
          <div>Analyze subscriber churn across high-ARPU fiber segments and simulate a 15% reduction strategy using proactive outreach.</div>
        </div>

        <div class="bubble">
          <div class="meta">
            <span class="meta-left">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none">
                <path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/>
              </svg>
              Gemini Agent · Reasoning Chain (Expanded):
            </span>
          </div>
          <ul class="chain">
            <li>✓ Parsed intent: 15% churn reduction on high-ARPU fiber</li>
            <li>✓ Queried subscriber feature store (142,850 accounts)</li>
            <li>✓ Computed predictive risk &amp; SHAP feature attribution</li>
            <li>✓ Synthesized prescriptive campaign intervention plan</li>
          </ul>
        </div>

        <div class="bubble">
          <div class="meta">
            <span class="meta-left">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none">
                <path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/>
              </svg>
              Gemini
            </span>
          </div>
          <div>
            I have analyzed the 42,480 high-ARPU fiber accounts. The model predicts a 5.18% baseline churn, driven primarily by Support Tickets and Month-to-Month contracts.<br/><br/>
            I have updated your dashboard with a simulated proactive intervention strategy targeting 1,850 high-risk accounts. This reaches your 15% reduction target, saving $1.42M ARR at an estimated 4.8x ROI.<br/><br/>
            Would you like me to generate the targeted customer list or draft the retention offer script?
          </div>
          <div class="chips">
            <button class="chip" onclick="sendChip('Generate customer outreach list')">
              <svg width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/></svg>
              Generate customer outreach list
            </button>
            <button class="chip" onclick="sendChip('Explain top SHAP drivers')">
              <svg width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/></svg>
              Explain top SHAP drivers
            </button>
            <button class="chip" onclick="sendChip('Simulate $50k budget ROI')">
              <svg width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/></svg>
              Simulate $50k budget ROI
            </button>
            <button class="chip" onclick="sendChip('View SQL query')">
              <svg width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/></svg>
              View SQL query
            </button>
          </div>
        </div>
      </div>

      <div class="chat-f">
        <span class="tool-ico">🎤</span>
        <span class="tool-ico">📎</span>
        <input id="inp" class="inp" type="text" placeholder="Ask Gemini or type a command... (e.g., 'Draft retention offer script')" onkeydown="if(event.key==='Enter') sendMsg()" />
        <button class="send" onclick="sendMsg()">Send ➤</button>
      </div>
    </div>
  </div>
</div>

<script>
const GEMINI_SVG = `<svg width="13" height="13" viewBox="0 0 24 24" fill="none"><path d="M12 1.5C12.4 8.2 15.8 11.6 22.5 12C15.8 12.4 12.4 15.8 12 22.5C11.6 15.8 8.2 12.4 1.5 12C8.2 11.6 11.6 8.2 12 1.5Z" fill="url(#geminiStarGrad)"/></svg>`;

function fitStage() {
  const stage = document.getElementById('stage');
  const scale = Math.min(window.innerWidth / 1440, window.innerHeight / 820);
  stage.style.transform = `scale(${scale})`;
}

function drawTrend() {
  const c = document.getElementById('trend');
  const ctx = c.getContext('2d');
  const dpr = window.devicePixelRatio || 1;
  const r = c.getBoundingClientRect();
  c.width = r.width * dpr; c.height = r.height * dpr;
  ctx.scale(dpr, dpr);
  const w = r.width, h = r.height;
  ctx.clearRect(0, 0, w, h);

  const pL = 34, pR = 148, pT = 12, pB = 24;
  const pw = w - pL - pR, ph = h - pT - pB;

  ctx.strokeStyle = 'rgba(148,163,184,0.16)';
  ctx.fillStyle = '#94a3b8';
  ctx.font = '10px Inter, sans-serif';
  for (let i = 0; i <= 5; i++) {
    const y = pT + (ph * i) / 5;
    ctx.beginPath(); ctx.moveTo(pL, y); ctx.lineTo(w - pR, y); ctx.stroke();
    ctx.fillText((6 - i) + '%', 6, y + 3.5);
  }

  const labels = ['Jan 1', 'Apr 22', 'Mar 23', 'Apr 24', 'Q4 26'];
  const hist = [2.0, 3.0, 3.3, 3.6, 5.4];
  const base = [2.0, 2.9, 3.6, 4.1, 5.18];
  const scen = [2.0, 2.8, 3.2, 3.4, 3.85];
  const xAt = (i) => pL + (pw * i) / (labels.length - 1);
  const yAt = (v) => pT + ph * (1 - (v - 1) / 5);

  ctx.fillStyle = 'rgba(45,212,191,0.22)';
  ctx.beginPath();
  scen.forEach((v, i) => { const x = xAt(i), y = yAt(v - 0.55); i ? ctx.lineTo(x,y) : ctx.moveTo(x,y); });
  for (let i = scen.length - 1; i >= 0; i--) ctx.lineTo(xAt(i), yAt(scen[i] + 0.55));
  ctx.closePath(); ctx.fill();

  const lx = xAt(2.05);
  ctx.save(); ctx.setLineDash([4, 4]); ctx.strokeStyle = 'rgba(148,163,184,0.45)';
  ctx.beginPath(); ctx.moveTo(lx, pT); ctx.lineTo(lx, pT + ph); ctx.stroke(); ctx.restore();

  ctx.fillStyle = 'rgba(20, 34, 66, 0.95)';
  ctx.strokeStyle = 'rgba(129,140,248,0.45)';
  ctx.fillRect(lx - 68, pT + 10, 136, 28);
  ctx.strokeRect(lx - 68, pT + 10, 136, 28);
  ctx.fillStyle = '#e2e8f0'; ctx.font = '9.5px Inter, sans-serif';
  ctx.fillText('Gemini Intervention', lx - 58, pT + 22);
  ctx.fillText('Launch (May 2026)', lx - 58, pT + 33);

  const line = (arr, col, dash=[]) => {
    ctx.save(); ctx.setLineDash(dash); ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.beginPath();
    arr.forEach((v, i) => { const x = xAt(i), y = yAt(v); i ? ctx.lineTo(x,y) : ctx.moveTo(x,y); });
    ctx.stroke(); ctx.restore();
  };
  line(base, '#94a3b8', [5, 5]);
  line(hist, '#3b82f6');
  line(scen, '#2dd4bf');

  ctx.fillStyle = '#f87171';
  ctx.beginPath(); ctx.arc(xAt(4), yAt(5.4), 4, 0, Math.PI * 2); ctx.fill();
  ctx.font = 'bold 11px Inter, sans-serif';
  ctx.fillText('5.4%', xAt(4) - 12, yAt(5.4) - 9);

  ctx.fillStyle = '#94a3b8'; ctx.font = '10px Inter, sans-serif';
  labels.forEach((l, i) => ctx.fillText(l, xAt(i) - 14, h - 6));

  const legX = w - pR + 14;
  let ly = pT + 12;
  ctx.strokeStyle = '#3b82f6'; ctx.lineWidth = 2.2;
  ctx.beginPath(); ctx.moveTo(legX, ly); ctx.lineTo(legX + 14, ly); ctx.stroke();
  ctx.fillStyle = '#cbd5e1'; ctx.fillText('Historical Data', legX + 19, ly + 3.5);

  ly += 24;
  ctx.save(); ctx.setLineDash([4, 4]); ctx.strokeStyle = '#94a3b8';
  ctx.beginPath(); ctx.moveTo(legX, ly); ctx.lineTo(legX + 14, ly); ctx.stroke(); ctx.restore();
  ctx.fillText('Baseline Forecast', legX + 19, ly + 3.5);

  ly += 24;
  ctx.strokeStyle = '#2dd4bf'; ctx.lineWidth = 2.2;
  ctx.beginPath(); ctx.moveTo(legX, ly); ctx.lineTo(legX + 14, ly); ctx.stroke();
  ctx.fillText('Gemini Intervention', legX + 19, ly + 3.5);
  ctx.fillStyle = '#94a3b8'; ctx.font = '9px Inter, sans-serif';
  ctx.fillText('Scenario', legX + 19, ly + 15);
  ctx.fillText('(95% Confidence)', legX + 19, ly + 26);
}

function drawShap() {
  const c = document.getElementById('shap');
  const ctx = c.getContext('2d');
  const dpr = window.devicePixelRatio || 1;
  const r = c.getBoundingClientRect();
  c.width = r.width * dpr; c.height = r.height * dpr;
  ctx.scale(dpr, dpr);
  const w = r.width, h = r.height;
  ctx.clearRect(0, 0, w, h);

  const items = [
    ['Support Tickets (90d)', 0.84],
    ['Month-to-Month Contract', 0.68],
    ['Network Latency Drops', 0.42],
    ['Low Account Tenure', 0.35],
    ['Monthly Bill Increase', 0.21],
  ];
  const step = h / items.length;
  items.forEach(([lbl, val], i) => {
    const y = i * step + 5;
    ctx.fillStyle = '#e2e8f0'; ctx.font = '10.5px Inter, sans-serif';
    ctx.fillText(lbl, 4, y + 16);
    const x0 = 152, mw = Math.max(40, w - x0 - 48);
    const bw = mw * (val / 0.9);
    const grad = ctx.createLinearGradient(x0, 0, x0 + bw, 0);
    grad.addColorStop(0, '#3b82f6');
    grad.addColorStop(1, i === 0 ? '#8b5cf6' : '#6366f1');
    ctx.fillStyle = grad;
    ctx.beginPath(); ctx.roundRect(x0, y + 3, bw, 20, 4); ctx.fill();
    ctx.fillStyle = '#f8fafc'; ctx.font = 'bold 10.5px Inter, sans-serif';
    ctx.fillText('+' + val.toFixed(2), x0 + bw + 8, y + 17);
  });
}

function drawDonut() {
  const c = document.getElementById('donut');
  const ctx = c.getContext('2d');
  ctx.clearRect(0, 0, c.width, c.height);
  const slices = [
    [0.42, '#3b82f6', '42%'],
    [0.31, '#22d3ee', '31%'],
    [0.18, '#818cf8', '18%'],
    [0.09, '#a855f7', '9%'],
  ];
  const cx = 80, cy = 75, rOuter = 62, rInner = 32;
  let start = -Math.PI / 2;
  slices.forEach(([pct, col, txt]) => {
    const end = start + pct * Math.PI * 2;
    ctx.beginPath(); ctx.moveTo(cx, cy); ctx.arc(cx, cy, rOuter, start, end); ctx.closePath();
    ctx.fillStyle = col; ctx.fill();
    const mid = (start + end) / 2;
    ctx.fillStyle = '#f8fafc'; ctx.font = 'bold 10.5px Inter, sans-serif';
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.fillText(txt, cx + Math.cos(mid) * 48, cy + Math.sin(mid) * 48);
    start = end;
  });
  ctx.beginPath(); ctx.arc(cx, cy, rInner, 0, Math.PI * 2);
  ctx.fillStyle = '#121b33'; ctx.fill();
}

function sim() {
  const b = Number(document.getElementById('bSl').value);
  const inc = Number(document.getElementById('iSl').value);
  const th = Number(document.getElementById('tSl').value) / 100;
  document.getElementById('bLbl').textContent = '$' + b.toLocaleString();
  document.getElementById('iLbl').textContent = '$' + inc + '/mo';
  document.getElementById('tLbl').textContent = '>' + th.toFixed(2) + ' SHAP';
  document.getElementById('vA').textContent = '$' + b.toLocaleString();
  document.getElementById('vB').textContent = '$' + inc + '/mo';
  document.getElementById('vC').textContent = '>' + th.toFixed(2) + ' SHAP';
  document.getElementById('barA').style.height = Math.min(92, 32 + (b / 120000) * 60) + '%';
  document.getElementById('barB').style.height = Math.min(94, 38 + (inc / 40) * 56) + '%';
  document.getElementById('barC').style.height = Math.min(98, 52 + ((th - 0.45) / 0.4) * 46) + '%';
}

function addMsg(role, html) {
  const b = document.getElementById('chatB');
  const d = document.createElement('div');
  d.className = 'bubble';
  const prefix = role === 'Gemini' ? GEMINI_SVG + ' ' : '<span class="avatar">U</span>';
  d.innerHTML = `<div class="meta"><span class="meta-left">${prefix}${role}</span></div><div>${html}</div>`;
  b.appendChild(d); b.scrollTop = b.scrollHeight;
}

function sendMsg() {
  const inp = document.getElementById('inp');
  const q = inp.value.trim();
  if (!q) return;
  addMsg('You', q); inp.value = '';
  sendChip(q, true);
}

function sendChip(cmd, skip=false) {
  if (!skip) addMsg('You', cmd);
  const l = cmd.toLowerCase();
  let r = 'Grounded in governed subscriber features and LightGBM + SHAP outputs for 142,850 accounts.';
  if (l.includes('sql')) r = '<code>SELECT segment, COUNT(*) AS high_risk_cnt, SUM(arr_rm) AS exposed_arr FROM gold_churn_scores WHERE risk_band = \'High\' GROUP BY 1;</code>';
  else if (l.includes('shap')) r = 'Top SHAP drivers remain <strong>Support Tickets (90d)</strong> (+0.84) and <strong>Month-to-Month Contract</strong> (+0.68).';
  else if (l.includes('roi') || l.includes('50k')) r = 'At a $50,000 budget, estimated retention savings reach ~$1.58M ARR (~4.9x ROI) across prioritized fiber accounts.';
  else if (l.includes('outreach')) r = 'Prepared prioritized outreach cohort for 1,850 high-risk fiber accounts with dedicated technician + credit offers.';
  addMsg('Gemini', r);
}

function act(id) {
  addMsg('Gemini', `Queued proactive retention workflow for <strong>${id}</strong> (grounded in churn probability & SHAP risk signals).`);
}

function clrChat() {
  document.getElementById('chatB').innerHTML =
    `<div class="bubble"><div class="meta"><span class="meta-left">${GEMINI_SVG} Gemini</span></div><div>Chat cleared. Ask Gemini about high-ARPU fiber churn, SHAP drivers, or retention simulations.</div></div>`;
}

window.addEventListener('resize', () => { fitStage(); drawTrend(); drawShap(); });
fitStage(); drawTrend(); drawShap(); drawDonut(); sim();
</script>
</body>
</html>
"""

components.html(html_code, height=820, scrolling=False)