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
    --stage-w: 1280px;
    --stage-h: 720px;
    --bg-shell: #050811;
    --bg-left: #0a1020;
    --bg-card: #101930;
    --bg-chat: #0c1428;
    --border: rgba(125, 152, 219, 0.24);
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

  /* Locked 16:9 reference stage scaled uniformly to match viewport */
  .viewport-wrap {
    width: 100vw;
    height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    background: var(--bg-shell);
  }
  .stage {
    width: var(--stage-w);
    height: var(--stage-h);
    flex-shrink: 0;
    display: grid;
    grid-template-columns: 854px 426px; /* ~66.7% / 33.3% exact 1280px split */
    transform-origin: center center;
    box-shadow: 0 20px 60px rgba(0, 0, 0, 0.65);
    overflow: hidden;
  }

  .gemini-spark {
    display: inline-block;
    vertical-align: middle;
    flex-shrink: 0;
  }

  .left {
    background: radial-gradient(circle at 18% 0%, #16244b 0%, var(--bg-left) 58%);
    padding: 10px 12px;
    display: flex;
    flex-direction: column;
    gap: 7px;
    border-right: 1px solid var(--border);
    overflow: hidden;
  }
  .header {
    display: flex;
    align-items: center;
    gap: 9px;
  }
  .logo {
    width: 28px;
    height: 28px;
    border-radius: 7px;
    background: linear-gradient(135deg, #1b2a56, #0f172a);
    border: 1px solid rgba(129, 140, 248, 0.45);
    display: grid;
    place-items: center;
  }
  .title { font-size: 14px; font-weight: 700; line-height: 1.15; }
  .sub { font-size: 8.5px; letter-spacing: 0.05em; color: var(--muted); }
  .sub b { color: #cbd5e1; font-weight: 500; margin-left: 8px; }

  .trace {
    background: rgba(19, 30, 59, 0.9);
    border: 1px solid var(--border);
    border-radius: 6px;
    padding: 4px 9px;
    font-size: 9.5px;
    color: #cbd5e1;
    display: flex;
    gap: 6px;
    align-items: center;
    white-space: nowrap;
  }
  .trace .lbl { color: #93c5fd; font-weight: 600; }
  .trace .act { color: #67e8f9; font-weight: 600; }

  .kpis {
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    gap: 7px;
  }
  .kpi {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 6px 8px;
  }
  .kpi-t { font-size: 8.5px; color: var(--muted); }
  .kpi-v { font-size: 16px; font-weight: 700; margin-top: 2px; }
  .kpi-m { font-size: 8px; color: var(--muted); margin-top: 2px; display: flex; gap: 4px; align-items: center; }
  .r { color: #fb7185; }
  .g { color: #4ade80; background: rgba(34,197,94,0.15); padding: 1px 4px; border-radius: 4px; }
  .b { color: #93c5fd; background: rgba(99,102,241,0.22); padding: 1px 4px; border-radius: 4px; }

  .mid {
    display: grid;
    grid-template-columns: 1.38fr 1fr;
    gap: 7px;
    height: 214px;
  }
  .card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 7px 9px;
    display: flex;
    flex-direction: column;
    min-height: 0;
  }
  .ct { font-size: 10.5px; font-weight: 700; }
  .cs { font-size: 8.5px; color: var(--muted); margin-bottom: 3px; }

  .sim-row {
    display: grid;
    grid-template-columns: 1.06fr 1fr;
    gap: 7px;
    height: 150px;
  }
  .sliders { display: flex; flex-direction: column; justify-content: space-around; flex: 1; }
  .s-item label { display: flex; justify-content: space-between; font-size: 9px; color: #cbd5e1; margin-bottom: 1px; }
  .s-item input { width: 100%; accent-color: #6366f1; cursor: pointer; height: 14px; }
  .seg-body { display: grid; grid-template-columns: 1.08fr 1fr; gap: 7px; align-items: center; flex: 1; min-height: 0; }
  .bars { display: grid; grid-template-columns: repeat(3, 1fr); gap: 5px; height: 100%; align-items: end; padding-top: 6px; }
  .bcol { display: flex; flex-direction: column; align-items: center; gap: 2px; height: 100%; justify-content: flex-end; }
  .bval { font-size: 8px; font-weight: 700; }
  .bbar { width: 100%; border-radius: 3px 3px 0 0; transition: height 0.2s ease; }
  .blbl { font-size: 7.5px; color: var(--muted); text-align: center; line-height: 1.08; }
  .legend { font-size: 8px; color: #cbd5e1; display: flex; flex-direction: column; gap: 3px; }
  .dot { display: inline-block; width: 6px; height: 6px; border-radius: 50%; margin-right: 4px; }

  .tbl-card {
    background: var(--bg-card);
    border: 1px solid var(--border);
    border-radius: 7px;
    padding: 6px 9px;
    height: 126px;
    display: flex;
    flex-direction: column;
  }
  table { width: 100%; border-collapse: collapse; font-size: 9px; margin-top: 3px; }
  th { color: var(--muted); text-align: left; padding: 2px 5px; border-bottom: 1px solid var(--border); font-weight: 600; }
  td { padding: 4px 5px; border-bottom: 1px solid rgba(148,163,184,0.12); color: #e2e8f0; }
  .hi { color: #fb7185; font-weight: 700; }
  .act-btn {
    background: #1d2942;
    color: #e2e8f0;
    border: 1px solid rgba(148,163,184,0.35);
    border-radius: 4px;
    padding: 1px 7px;
    font-size: 8px;
    cursor: pointer;
  }
  .act-btn:hover { background: #4f46e5; }

  .right {
    background: var(--bg-chat);
    display: flex;
    flex-direction: column;
    height: 720px;
    overflow: hidden;
  }
  .chat-h {
    padding: 9px 11px;
    border-bottom: 1px solid var(--border);
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
  }
  .chat-t { font-size: 13px; font-weight: 700; display: flex; align-items: center; gap: 6px; }
  .chat-s { font-size: 8.5px; color: var(--muted); margin-top: 2px; display: flex; gap: 6px; align-items: center; }
  .pill { background: rgba(34,197,94,0.16); color: #4ade80; padding: 1px 6px; border-radius: 999px; font-size: 8px; font-weight: 600; }
  .win-ctrls { display: flex; align-items: center; gap: 5px; }
  .clr { background: #16203d; color: #cbd5e1; border: 1px solid var(--border); border-radius: 5px; padding: 2px 7px; font-size: 8.5px; cursor: pointer; }
  .chat-b {
    flex: 1;
    overflow-y: auto;
    padding: 9px 11px;
    display: flex;
    flex-direction: column;
    gap: 8px;
  }
  .bubble {
    background: rgba(23, 35, 68, 0.78);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 8px 10px;
    font-size: 9.8px;
    line-height: 1.4;
  }
  .meta { display: flex; justify-content: space-between; align-items: center; font-size: 9.2px; font-weight: 700; color: #c7d2fe; margin-bottom: 4px; gap: 5px; }
  .meta-left { display: flex; align-items: center; gap: 5px; }
  .tm { color: var(--muted); font-weight: 400; font-size: 8.2px; }
  .chain { list-style: none; display: flex; flex-direction: column; gap: 2px; color: #cbd5e1; font-size: 9.2px; }
  .chips { display: grid; grid-template-columns: 1fr 1fr; gap: 5px; margin-top: 7px; }
  .chip {
    background: #141f3d;
    border: 1px solid var(--border);
    color: #e2e8f0;
    border-radius: 6px;
    padding: 5px 6px;
    font-size: 8.6px;
    text-align: left;
    cursor: pointer;
    display: flex;
    align-items: center;
    gap: 4px;
  }
  .chip:hover { border-color: #818cf8; background: #1c2b54; }
  .chat-f {
    padding: 8px 10px;
    border-top: 1px solid var(--border);
    background: #090f20;
    display: flex;
    gap: 6px;
    align-items: center;
  }
  .inp {
    flex: 1;
    background: #121c38;
    border: 1px solid rgba(129,140,248,0.5);
    border-radius: 6px;
    padding: 6px 8px;
    color: #f8fafc;
    font-size: 9.2px;
    outline: none;
  }
  .send {
    background: linear-gradient(135deg, #4f46e5, #6366f1);
    color: #fff;
    border: none;
    border-radius: 6px;
    padding: 6px 11px;
    font-size: 9.2px;
    font-weight: 700;
    cursor: pointer;
  }
</style>
</head>
<body>
<svg width="0" height="0" style="position:absolute;">
  <defs>
    <linearGradient id="geminiGrad" x1="0%" y1="0%" x2="100%" y2="100%">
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
        <div class="logo">
          <svg class="gemini-spark" width="18" height="18" viewBox="0 0 24 24" fill="none">
            <path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/>
          </svg>
        </div>
        <div>
          <div class="title">Gemini Agentic GenBI</div>
          <div class="sub">ENTERPRISE PREDICTIVE ANALYTICS · v4.2 <b>Workspace: Subscriber Retention &amp; Risk</b></div>
        </div>
      </div>

      <div class="trace">
        <span class="lbl">Gemini Agentic Trace:</span>
        <span>1. Intent Parser (✓ Done)</span><span>→</span>
        <span>2. Feature Retrieval (✓ Done)</span><span>→</span>
        <span>3. Predictive Ensemble &amp; SHAP (✓ Done)</span><span>→</span>
        <span class="act">4. Prescriptive Simulation (✓ Active)</span>
      </div>

      <div class="kpis">
        <div class="kpi">
          <div class="kpi-t">Total Subscribers (At Risk)</div>
          <div class="kpi-v">142,850</div>
          <div class="kpi-m"><span class="r">12,410 High Risk · +2.1%</span></div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Predicted Churn (90d Forecast)</div>
          <div class="kpi-v">4.21%</div>
          <div class="kpi-m"><span class="g">↓ -18.7%</span><span>vs 5.18% Baseline</span></div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Exposed Revenue at Risk</div>
          <div class="kpi-v">$3.84M ARR</div>
          <div class="kpi-m">Avg ARPU: $94.20 · 8.7% Total</div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Gemini Model ROC-AUC</div>
          <div class="kpi-v">89.4%</div>
          <div class="kpi-m"><span class="b">High-accuracy</span><span>LightGBM</span></div>
        </div>
        <div class="kpi">
          <div class="kpi-t">Projected Intervention Savings</div>
          <div class="kpi-v">$1.42M Saved</div>
          <div class="kpi-m">Est. ROI: 312% · 1,480 saved</div>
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

      <div class="sim-row">
        <div class="card">
          <div class="ct">Prescriptive Retention Simulator</div>
          <div class="sliders">
            <div class="s-item">
              <label><span>Outreach Budget</span><span id="bLbl">$45,000</span></label>
              <input id="bSl" type="range" min="15000" max="120000" step="5000" value="45000" oninput="sim()" />
            </div>
            <div class="s-item">
              <label><span>Proactive Incentive</span><span id="iLbl">$15/mo</span></label>
              <input id="iSl" type="range" min="5" max="40" step="5" value="15" oninput="sim()" />
            </div>
            <div class="s-item">
              <label><span>Risk Threshold</span><span id="tLbl">&gt;0.65 SHAP</span></label>
              <input id="tSl" type="range" min="45" max="85" step="5" value="65" oninput="sim()" />
            </div>
          </div>
        </div>

        <div class="card">
          <div class="ct">Agent Segment Breakdown</div>
          <div class="seg-body">
            <div style="display:flex; align-items:center; gap:6px;">
              <canvas id="donut" width="70" height="70"></canvas>
              <div class="legend">
                <div><span class="dot" style="background:#38bdf8;"></span>Fiber High-ARPU (42%)</div>
                <div><span class="dot" style="background:#22d3ee;"></span>5G Prepaid (31%)</div>
                <div><span class="dot" style="background:#818cf8;"></span>Family Bundles (18%)</div>
                <div><span class="dot" style="background:#a855f7;"></span>Digital Power Users (9%)</div>
              </div>
            </div>
            <div class="bars">
              <div class="bcol">
                <div class="bval" id="vA">$45,000</div>
                <div class="bbar" id="barA" style="height:56%; background:linear-gradient(180deg,#38bdf8,#2563eb);"></div>
                <div class="blbl">Scenario A<br/>Proactive Offer</div>
              </div>
              <div class="bcol">
                <div class="bval" id="vB">$15/mo</div>
                <div class="bbar" id="barB" style="height:72%; background:linear-gradient(180deg,#2dd4bf,#0d9488);"></div>
                <div class="blbl">Scenario B<br/>Tech Intervention</div>
              </div>
              <div class="bcol">
                <div class="bval" id="vC">&gt;0.65 SHAP</div>
                <div class="bbar" id="barC" style="height:92%; background:linear-gradient(180deg,#818cf8,#4f46e5);"></div>
                <div class="blbl">Scenario C<br/>Gemini Hybrid Optimal</div>
              </div>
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
          </tbody>
        </table>
      </div>
    </div>

    <div class="right">
      <div class="chat-h">
        <div>
          <div class="chat-t">
            <svg class="gemini-spark" width="15" height="15" viewBox="0 0 24 24" fill="none">
              <path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/>
            </svg>
            Gemini for GenBI
          </div>
          <div class="chat-s">
            <span>Agent Active · Gemini 1.5 Pro · Reasoning &amp; Action Mode</span>
            <span class="pill">● Online</span>
          </div>
        </div>
        <div class="win-ctrls">
          <button class="clr" onclick="clrChat()">Clear Chat</button>
        </div>
      </div>

      <div class="chat-b" id="chatB">
        <div class="bubble">
          <div class="meta"><span class="meta-left">You</span><span class="tm">10:24 AM</span></div>
          <div>Analyze subscriber churn across high-ARPU fiber segments and simulate a 15% reduction strategy using proactive outreach.</div>
        </div>

        <div class="bubble">
          <div class="meta">
            <span class="meta-left">
              <svg class="gemini-spark" width="13" height="13" viewBox="0 0 24 24" fill="none">
                <path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/>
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
              <svg class="gemini-spark" width="13" height="13" viewBox="0 0 24 24" fill="none">
                <path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/>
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
              <svg class="gemini-spark" width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/></svg>
              Generate customer outreach list
            </button>
            <button class="chip" onclick="sendChip('Explain top SHAP drivers')">
              <svg class="gemini-spark" width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/></svg>
              Explain top SHAP drivers
            </button>
            <button class="chip" onclick="sendChip('Simulate $50k budget ROI')">
              <svg class="gemini-spark" width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/></svg>
              Simulate $50k budget ROI
            </button>
            <button class="chip" onclick="sendChip('View SQL query')">
              <svg class="gemini-spark" width="11" height="11" viewBox="0 0 24 24" fill="none"><path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/></svg>
              View SQL query
            </button>
          </div>
        </div>
      </div>

      <div class="chat-f">
        <input id="inp" class="inp" type="text" placeholder="Ask Gemini or type a command... (e.g., 'Draft retention offer script')" onkeydown="if(event.key==='Enter') sendMsg()" />
        <button class="send" onclick="sendMsg()">Send ➤</button>
      </div>
    </div>
  </div>
</div>

<script>
const GEMINI_SVG = `<svg class="gemini-spark" width="13" height="13" viewBox="0 0 24 24" fill="none"><path d="M12 2C12.3 8.1 15.9 11.7 22 12C15.9 12.3 12.3 15.9 12 22C11.7 15.9 8.1 12.3 2 12C8.1 11.7 11.7 8.1 12 2Z" fill="url(#geminiGrad)"/></svg>`;

function fitStage() {
  const stage = document.getElementById('stage');
  const scale = Math.min(window.innerWidth / 1280, window.innerHeight / 720);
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

  const pL = 28, pR = 12, pT = 10, pB = 18;
  const pw = w - pL - pR, ph = h - pT - pB;
  ctx.strokeStyle = 'rgba(148,163,184,0.18)'; ctx.fillStyle = '#94a3b8'; ctx.font = '8.5px Inter, sans-serif';
  for (let i = 0; i <= 5; i++) {
    const y = pT + (ph * i) / 5;
    ctx.beginPath(); ctx.moveTo(pL, y); ctx.lineTo(w - pR, y); ctx.stroke();
    ctx.fillText((6 - i) + '%', 4, y + 3);
  }
  const labels = ['Jan 1', 'Apr 22', 'Mar 23', 'Apr 24', 'Q4 26'];
  const hist = [2.4, 3.1, 4.9, 4.5, 5.4];
  const base = [2.4, 3.2, 4.4, 4.8, 5.18];
  const scen = [2.4, 3.0, 3.9, 3.7, 3.5];
  const xAt = (i) => pL + (pw * i) / (labels.length - 1);
  const yAt = (v) => pT + ph * (1 - (v - 1) / 5);

  ctx.fillStyle = 'rgba(34,211,238,0.14)';
  ctx.beginPath();
  scen.forEach((v, i) => { const x = xAt(i), y = yAt(v - 0.35); i ? ctx.lineTo(x,y) : ctx.moveTo(x,y); });
  for (let i = scen.length - 1; i >= 0; i--) ctx.lineTo(xAt(i), yAt(scen[i] + 0.35));
  ctx.closePath(); ctx.fill();

  const line = (arr, col, dash=[]) => {
    ctx.save(); ctx.setLineDash(dash); ctx.strokeStyle = col; ctx.lineWidth = 2; ctx.beginPath();
    arr.forEach((v, i) => { const x = xAt(i), y = yAt(v); i ? ctx.lineTo(x,y) : ctx.moveTo(x,y); });
    ctx.stroke(); ctx.restore();
  };
  line(base, '#94a3b8', [4,4]);
  line(hist, '#6366f1');
  line(scen, '#22d3ee');

  labels.forEach((l, i) => ctx.fillText(l, xAt(i) - 12, h - 4));
  ctx.fillStyle = '#fb7185'; ctx.fillText('5.4%', xAt(4) - 16, yAt(5.4) - 5);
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
    ['Support Tickets (90d)', 0.84, '#6366f1'],
    ['Month-to-Month Contract', 0.68, '#4f46e5'],
    ['Network Latency Drops', 0.42, '#0ea5e9'],
    ['Low Account Tenure', 0.35, '#06b6d4'],
    ['Monthly Bill Increase', 0.21, '#8b5cf6'],
  ];
  const step = h / items.length;
  items.forEach(([lbl, val, col], i) => {
    const y = i * step + 6;
    ctx.fillStyle = '#cbd5e1'; ctx.font = '8.8px Inter, sans-serif';
    ctx.fillText(lbl, 2, y + 11);
    const x0 = 128, mw = Math.max(36, w - x0 - 36);
    ctx.fillStyle = col; ctx.fillRect(x0, y + 2, mw * (val / 0.9), 12);
    ctx.fillStyle = '#e2e8f0'; ctx.fillText('+' + val.toFixed(2), x0 + mw * (val / 0.9) + 4, y + 11);
  });
}

function drawDonut() {
  const c = document.getElementById('donut');
  const ctx = c.getContext('2d');
  const slices = [[0.42, '#38bdf8'], [0.31, '#22d3ee'], [0.18, '#818cf8'], [0.09, '#a855f7']];
  let start = -Math.PI / 2;
  slices.forEach(([pct, col]) => {
    const end = start + pct * Math.PI * 2;
    ctx.beginPath(); ctx.arc(35, 35, 25, start, end);
    ctx.strokeStyle = col; ctx.lineWidth = 10; ctx.stroke();
    start = end;
  });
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
  document.getElementById('barA').style.height = Math.min(95, 30 + (b / 120000) * 65) + '%';
  document.getElementById('barB').style.height = Math.min(95, 35 + (inc / 40) * 60) + '%';
  document.getElementById('barC').style.height = Math.min(98, 50 + ((th - 0.45) / 0.4) * 48) + '%';
}

function addMsg(role, html) {
  const b = document.getElementById('chatB');
  const d = document.createElement('div');
  d.className = 'bubble';
  const prefix = role === 'Gemini' ? GEMINI_SVG + ' ' : '';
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

components.html(html_code, height=720, scrolling=False)