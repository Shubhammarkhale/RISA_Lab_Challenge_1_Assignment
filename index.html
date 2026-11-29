<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>CampusFest Growth Command Center</title>
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.3/dist/chart.umd.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/xlsx@0.18.5/dist/xlsx.full.min.js"></script>
  <style>
    :root {
      --bg: #F5F3EE;
      --card: #FFFFFF;
      --sidebar: #ECE8DF;
      --text: #1E242B;
      --muted: #5C6670;
      --border: #E2DED5;
      --green: #2E8B57;
      --green-soft: #6ECF9E;
      --amber: #C99700;
      --amber-soft: #F2D377;
      --indigo: #4F46E5;
      --indigo-soft: #727CF5;
      --red: #DC2626;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
    body { background: var(--bg); color: var(--text); line-height: 1.5; }

    /* Header */
    header {
      background: var(--card);
      border-bottom: 1px solid var(--border);
      padding: 16px 28px;
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
    }
    .brand h1 { font-size: 1.35rem; font-weight: 700; }
    .brand p { font-size: 0.85rem; color: var(--muted); }
    .header-actions { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
    .btn {
      padding: 8px 14px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--card);
      color: var(--text);
      font-size: 0.85rem;
      font-weight: 600;
      cursor: pointer;
      transition: 0.15s;
    }
    .btn:hover { background: #F0ECE3; }
    .btn-primary { background: var(--green); color: #fff; border-color: var(--green); }
    .btn-primary:hover { background: #257347; }
    .btn-indigo { background: var(--indigo); color: #fff; border-color: var(--indigo); }
    .btn-indigo:hover { background: #4338CA; }

    main { max-width: 1360px; margin: 0 auto; padding: 22px 24px 48px; }

    /* KPI Grid */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 14px;
      margin-bottom: 22px;
    }
    .kpi-card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.03);
    }
    .kpi-label { font-size: 0.76rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--muted); font-weight: 700; }
    .kpi-val { font-size: 1.65rem; font-weight: 700; margin: 4px 0 2px; }
    .kpi-sub { font-size: 0.8rem; color: var(--muted); }

    /* Tabs */
    .tabs { display: flex; gap: 8px; border-bottom: 1px solid var(--border); margin-bottom: 20px; flex-wrap: wrap; }
    .tab-btn {
      padding: 10px 16px;
      background: transparent;
      border: none;
      border-bottom: 3px solid transparent;
      font-size: 0.92rem;
      font-weight: 600;
      color: var(--muted);
      cursor: pointer;
    }
    .tab-btn.active { color: var(--green); border-bottom-color: var(--green); }
    .tab-panel { display: none; }
    .tab-panel.active { display: block; }

    /* Cards & Layouts */
    .grid-2 { display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 18px; margin-bottom: 18px; }
    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 18px 20px;
      margin-bottom: 18px;
    }
    .card h2 { font-size: 1.05rem; margin-bottom: 12px; }
    .muted { color: var(--muted); font-size: 0.85rem; }

    /* Tables */
    .table-wrap { overflow-x: auto; }
    table { width: 100%; border-collapse: collapse; font-size: 0.86rem; }
    th, td { text-align: left; padding: 10px 12px; border-bottom: 1px solid var(--border); }
    th { background: #FAF8F4; font-weight: 700; color: var(--muted); font-size: 0.78rem; text-transform: uppercase; }
    tr:hover td { background: #FCFAF6; }

    .badge { padding: 3px 9px; border-radius: 999px; font-size: 0.75rem; font-weight: 700; display: inline-block; }
    .badge-scale { background: #DCFCE7; color: #166534; }
    .badge-opt { background: #FEF3C7; color: #92400E; }
    .badge-stop { background: #FEE2E2; color: #991B1B; }

    /* Forms & Sliders */
    .form-row { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin-bottom: 12px; }
    label { display: block; font-size: 0.8rem; font-weight: 600; color: var(--muted); margin-bottom: 4px; }
    input[type="text"], input[type="number"], input[type="date"], select {
      width: 100%; padding: 8px 10px; border: 1px solid var(--border); border-radius: 7px; font-size: 0.88rem; background: #fff;
    }
    input[type="range"] { width: 100%; accent-color: var(--green); }

    /* Chat */
    .chat-box {
      height: 390px;
      overflow-y: auto;
      border: 1px solid var(--border);
      border-radius: 8px;
      padding: 14px;
      background: #FAF8F4;
      margin-bottom: 12px;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
    .msg { max-width: 85%; padding: 10px 14px; border-radius: 10px; font-size: 0.88rem; white-space: pre-wrap; }
    .msg-bot { align-self: flex-start; background: var(--card); border: 1px solid var(--border); }
    .msg-user { align-self: flex-end; background: var(--green); color: #fff; }
    .quick-prompts { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 12px; }
    .chat-input-row { display: flex; gap: 8px; }
    .chat-input-row input { flex: 1; }
    .confirm-box {
      background: #EEF2FF;
      border: 1px solid #C7D2FE;
      border-radius: 8px;
      padding: 12px;
      margin-bottom: 12px;
      display: none;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }
  </style>
</head>
<body>

<header>
  <div class="brand">
    <h1>CampusFest Growth Command Center</h1>
    <p>Challenge A: Attendee Growth | Deduplicated 2025 Baseline &amp; 2026 Strategy Copilot</p>
  </div>
  <div class="header-actions">
    <label class="btn" style="margin:0;">
      Upload Modified .xlsx
      <input type="file" id="xlsxUpload" accept=".xlsx" style="display:none;" />
    </label>
    <button class="btn" onclick="resetWorkspace()">Reset Workspace</button>
  </div>
</header>

<main>
  <!-- Top KPIs -->
  <section class="kpi-grid" id="kpiGrid"></section>

  <!-- Navigation Tabs -->
  <nav class="tabs">
    <button class="tab-btn active" onclick="switchTab('measure', this)">1. Measure &amp; Diagnose</button>
    <button class="tab-btn" onclick="switchTab('strategy', this)">2. 2026 Strategy &amp; Simulator</button>
    <button class="tab-btn" onclick="switchTab('execution', this)">3. Campaign &amp; Task Execution</button>
    <button class="tab-btn" onclick="switchTab('analyst', this)">4. Embedded Growth Analyst</button>
  </nav>

  <!-- TAB 1: MEASURE & DIAGNOSE -->
  <section id="tab-measure" class="tab-panel active">
    <div class="grid-2">
      <div class="card">
        <h2>End-to-End Attendee Funnel</h2>
        <canvas id="funnelChart" height="200"></canvas>
      </div>
      <div class="card">
        <h2>Registration Pacing vs. 2,800 Cap</h2>
        <canvas id="pacingChart" height="200"></canvas>
      </div>
    </div>

    <div class="card">
      <h2>Channel Diagnostics: CAC (₹) vs. Show-Up Rate (%)</h2>
      <canvas id="scatterChart" height="110"></canvas>
    </div>

    <div class="card">
      <h2>Campaign Performance Breakdown</h2>
      <div class="table-wrap">
        <table id="campaignTable">
          <thead>
            <tr>
              <th>ID</th>
              <th>Campaign</th>
              <th>Owner</th>
              <th>Identified</th>
              <th>Registrants</th>
              <th>Verified Visitors</th>
              <th>Show-Up %</th>
              <th>Spend (₹)</th>
              <th>CAC (₹)</th>
              <th>Gate Holds</th>
              <th>Opt-Out %</th>
              <th>Signal</th>
            </tr>
          </thead>
          <tbody></tbody>
        </table>
      </div>
      <p class="muted" style="margin-top:10px;" id="auditNote">
        Data Hygiene: Deduplicated 2 daily marketing rows, 4 registration history rows, and 20 check-in rows by stable ID; excluded 60 non-external records (40 internal, 10 staff, 10 test).
      </p>
    </div>
  </section>

  <!-- TAB 2: 2026 STRATEGY & SIMULATOR -->
  <section id="tab-strategy" class="tab-panel">
    <div class="card">
      <h2>Weighted ICE Prioritization (2026 Strategy Assumptions)</h2>
      <p class="muted" style="margin-bottom:12px;">
        Formula: <strong>[2 × Impact + Confidence + Ease] ÷ 4</strong>. Shifts ₹96,000 from paid media (C03 cut 100%, C02 trimmed 40%) plus ₹25,540 reserve into student-led loops.
      </p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Rank</th>
              <th>Bet</th>
              <th>ICE Score</th>
              <th>Base Budget → Visitors</th>
              <th>Stretch Budget → Visitors</th>
              <th>Scale Threshold</th>
              <th>Stop Threshold</th>
            </tr>
          </thead>
          <tbody id="betsTableBody"></tbody>
        </table>
      </div>
    </div>

    <div class="card">
      <h2>Interactive 2026 Budget Reallocation Simulator</h2>
      <div class="form-row">
        <div>
          <label>BET-1 Contingent Bundles: ₹<span id="valB1">50000</span></label>
          <input type="range" id="slB1" min="20000" max="65000" step="2500" value="50000" oninput="updateSimulator()" />
        </div>
        <div>
          <label>BET-2 Tiered Squad Referrals: ₹<span id="valB2">35540</span></label>
          <input type="range" id="slB2" min="15000" max="50000" step="1000" value="35540" oninput="updateSimulator()" />
        </div>
        <div>
          <label>BET-4 Search &amp; Niche Clubs: ₹<span id="valB4">18000</span></label>
          <input type="range" id="slB4" min="10000" max="30000" step="1000" value="18000" oninput="updateSimulator()" />
        </div>
        <div>
          <label>BET-3 Pre-Verified Passes: ₹<span id="valB3">8000</span></label>
          <input type="range" id="slB3" min="4000" max="15000" step="1000" value="8000" oninput="updateSimulator()" />
        </div>
        <div>
          <label>BET-5 24h WhatsApp/SMS Nudges: ₹<span id="valB5">10000</span></label>
          <input type="range" id="slB5" min="5000" max="20000" step="1000" value="10000" oninput="updateSimulator()" />
        </div>
      </div>
      <div class="kpi-grid" style="margin-top:14px; margin-bottom:0;" id="simKpis"></div>
    </div>
  </section>

  <!-- TAB 3: CAMPAIGN & TASK EXECUTION -->
  <section id="tab-execution" class="tab-panel">
    <div class="grid-2">
      <div class="card">
        <h2>Live Campaign Controls</h2>
        <p class="muted" style="margin-bottom:12px;">Changes persist in browser storage and immediately update all charts and Growth Analyst calculations.</p>
        <div class="form-row">
          <div>
            <label>Select Campaign</label>
            <select id="editCampSelect" onchange="populateCampEditor()"></select>
          </div>
          <div>
            <label>Adjusted Spend (₹)</label>
            <input type="number" id="editCampSpend" step="1000" min="0" />
          </div>
          <div>
            <label>Decision Status</label>
            <select id="editCampSignal">
              <option value="Scale">Scale</option>
              <option value="Optimize">Optimize</option>
              <option value="Stop / Cut">Stop / Cut</option>
            </select>
          </div>
        </div>
        <button class="btn btn-primary" onclick="saveCampaignEdit()">Save Campaign Update</button>
      </div>

      <div class="card">
        <h2>Add Action Item / Task</h2>
        <div class="form-row">
          <div>
            <label>Task Title</label>
            <input type="text" id="newTaskTitle" placeholder="e.g., Launch 48h QR check-in for C01" />
          </div>
          <div>
            <label>Campaign</label>
            <select id="newTaskCamp"></select>
          </div>
        </div>
        <div class="form-row">
          <div>
            <label>Owner</label>
            <select id="newTaskOwner">
              <option>Meera Iyer</option>
              <option>Arjun Verma</option>
              <option>Nisha Rao</option>
              <option>Dev Malhotra</option>
            </select>
          </div>
          <div>
            <label>Deadline</label>
            <input type="date" id="newTaskDue" value="2026-03-15" />
          </div>
          <div>
            <label>Priority</label>
            <select id="newTaskPrio">
              <option>High</option>
              <option>Medium</option>
              <option>Low</option>
            </select>
          </div>
        </div>
        <button class="btn btn-primary" onclick="addManualTask()">Add Task</button>
      </div>
    </div>

    <div class="card">
      <h2>Execution Task Tracker</h2>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>ID</th>
              <th>Title</th>
              <th>Campaign</th>
              <th>Owner</th>
              <th>Deadline</th>
              <th>Priority</th>
              <th>Status</th>
              <th>Action</th>
            </tr>
          </thead>
          <tbody id="tasksTableBody"></tbody>
        </table>
      </div>
    </div>
  </section>

  <!-- TAB 4: EMBEDDED GROWTH ANALYST -->
  <section id="tab-analyst" class="tab-panel">
    <div class="card">
      <h2>Embedded Growth Analyst &amp; Copilot (Zero API Key)</h2>
      <p class="muted" style="margin-bottom:12px;">
        Grounded in live campaign metrics and tasks. Supports follow-up questions, confirmable task creation, and honest uncertainty handling.
      </p>

      <div class="quick-prompts">
        <button class="btn" onclick="sendQuick('What are the biggest bottlenecks?')">What are the biggest bottlenecks?</button>
        <button class="btn" onclick="sendQuick('Compare all campaigns by CAC')">Compare all campaigns by CAC</button>
        <button class="btn" onclick="sendQuick('Diagnose C03')">Diagnose C03</button>
        <button class="btn" onclick="sendQuick('Create a task for it')">Create a task for it (Follow-up)</button>
        <button class="btn" onclick="sendQuick('What is our sponsorship revenue?')">Test Uncertainty (Sponsorship Revenue)</button>
      </div>

      <div class="chat-box" id="chatBox"></div>

      <div class="confirm-box" id="confirmBox">
        <div id="confirmText"></div>
        <div style="display:flex; gap:8px;">
          <button class="btn btn-indigo" onclick="confirmPendingTask()">Confirm &amp; Add Task</button>
          <button class="btn" onclick="dismissPendingTask()">Dismiss</button>
        </div>
      </div>

      <div class="chat-input-row">
        <input type="text" id="chatInput" placeholder="Ask about CAC, bottlenecks, C01–C07, 2026 bets, or type 'create task'..." onkeydown="if(event.key==='Enter') handleChat()" />
        <button class="btn btn-primary" onclick="handleChat()">Send</button>
      </div>
    </div>
  </section>
</main>

<script>
  // ---------------------------------------------------------------------------
  // 1. Preloaded Exact Deduplicated Dataset (Attendee Dataset.xlsx)
  // ---------------------------------------------------------------------------
  const DEFAULT_CAMPAIGNS = [
    { id: "C01", name: "Campus Ambassadors", owner: "Meera Iyer", identified: 600, registrants: 520, visitors: 390, spend: 42000, holds: 80, emails: 210, optOuts: 18, signalOverride: null },
    { id: "C02", name: "Paid Social", owner: "Arjun Verma", identified: 960, registrants: 680, visitors: 340, spend: 93000, holds: 0, emails: 450, optOuts: 117, signalOverride: null },
    { id: "C03", name: "Creator Partners", owner: "Nisha Rao", identified: 490, registrants: 350, visitors: 175, spend: 59000, holds: 0, emails: 228, optOuts: 43, signalOverride: null },
    { id: "C04", name: "College Partnerships", owner: "Meera Iyer", identified: 500, registrants: 450, visitors: 385, spend: 31000, holds: 0, emails: 162, optOuts: 16, signalOverride: null },
    { id: "C05", name: "Student Referrals", owner: "Dev Malhotra", identified: 410, registrants: 350, visitors: 275, spend: 19000, holds: 0, emails: 148, optOuts: 14, signalOverride: null },
    { id: "C06", name: "Organic Search", owner: "Arjun Verma", identified: 290, registrants: 250, visitors: 195, spend: 14000, holds: 0, emails: 102, optOuts: 11, signalOverride: null },
    { id: "C07", name: "Community Groups", owner: "Nisha Rao", identified: 250, registrants: 200, visitors: 165, spend: 16000, holds: 0, emails: 100, optOuts: 10, signalOverride: null }
  ];

  const DEFAULT_PACING = [
    { reg_date: "2025-01-20", cum: 2 }, { reg_date: "2025-01-27", cum: 41 },
    { reg_date: "2025-02-03", cum: 176 }, { reg_date: "2025-02-10", cum: 377 },
    { reg_date: "2025-02-17", cum: 671 }, { reg_date: "2025-02-24", cum: 965 },
    { reg_date: "2025-03-03", cum: 1195 }, { reg_date: "2025-03-10", cum: 1374 },
    { reg_date: "2025-03-17", cum: 1651 }, { reg_date: "2025-03-24", cum: 1987 },
    { reg_date: "2025-03-31", cum: 2337 }, { reg_date: "2025-04-07", cum: 2673 },
    { reg_date: "2025-04-10", cum: 2800 }
  ];

  const STRATEGY_BETS = [
    { rank: 1, id: "BET-1", name: "College Contingent Bundles (C04)", ice: 8.88, base: "₹35,000 → +295", stretch: "₹50,000 → +474", scale: "CAC < ₹105 & >65% commit", stop: "CAC > ₹150" },
    { rank: 2, id: "BET-2", name: "Tiered Squad Referrals (C05)", ice: 8.50, base: "₹25,000 → +231", stretch: "₹35,540 → +394", scale: ">0.35 friends & CAC < ₹95", stop: "CAC > ₹140 or >10% fake" },
    { rank: 3, id: "BET-4", name: "Search & Niche Communities (C06/C07)", ice: 7.63, base: "₹18,000 → +127", stretch: "₹18,000 → +154", scale: "CAC < ₹115 rising vol", stop: "CAC > ₹165" },
    { rank: 4, id: "BET-3", name: "Pre-Verified Ambassador Passes (C01)", ice: 7.38, base: "₹8,000 → +42", stretch: "₹8,000 → +51", scale: "<10 gate holds & <5% drop", stop: ">40 unverified passes" },
    { rank: 5, id: "BET-5", name: "24h WhatsApp/SMS Nudges (ALL)", ice: 7.25, base: "₹10,000 → +56", stretch: "₹10,000 → +73", scale: ">4% lift & <2% opt-out", stop: ">5% opt-outs" }
  ];

  const DEFAULT_TASKS = [
    { id: "TSK-01", title: "Remove 2,800 backend registration cap before launch", camp: "ALL", owner: "Arjun Verma", due: "2026-02-15", prio: "High", status: "In Progress" },
    { id: "TSK-02", title: "Launch 48h pre-verified QR ID upload for C01 Ambassadors", camp: "C01", owner: "Meera Iyer", due: "2026-03-10", prio: "High", status: "Open" },
    { id: "TSK-03", title: "Cut Creator Partners (C03) 100% and trim Paid Social (C02) 40%", camp: "C03", owner: "Nisha Rao", due: "2026-02-20", prio: "High", status: "Open" },
    { id: "TSK-04", title: "Sign 10+ student contingent MOUs across 45 partner colleges", camp: "C04", owner: "Meera Iyer", due: "2026-03-20", prio: "High", status: "Open" }
  ];

  const STORAGE_KEY = "campusfest_growth_center_v1";
  let state = loadState();
  let chatContext = { lastCampaignId: null };
  let pendingTask = null;
  let charts = {};

  function loadState() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) return JSON.parse(saved);
    } catch (e) {}
    return {
      campaigns: structuredClone(DEFAULT_CAMPAIGNS),
      pacing: structuredClone(DEFAULT_PACING),
      tasks: structuredClone(DEFAULT_TASKS),
      totalsOverride: { identified: 3625, registrants: 2800, visitors: 2050, budget: 300000, regGoal: 3200, visGoal: 2200 }
    };
  }

  function saveState() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
  }

  function resetWorkspace() {
    localStorage.removeItem(STORAGE_KEY);
    state = loadState();
    renderAll();
  }

  // ---------------------------------------------------------------------------
  // 2. Derived Metrics & Rendering
  // ---------------------------------------------------------------------------
  function enrichCampaign(c) {
    const showUp = c.registrants > 0 ? +(c.visitors / c.registrants * 100).toFixed(1) : 0;
    const cac = c.visitors > 0 ? +(c.spend / c.visitors).toFixed(2) : 0;
    const optOut = c.emails > 0 ? +(c.optOuts / c.emails * 100).toFixed(1) : 0;
    let signal = c.signalOverride;
    if (!signal) {
      if (cac > 200) signal = "Stop / Cut";
      else if (cac <= 115 && showUp >= 75) signal = "Scale";
      else signal = "Optimize";
    }
    return { ...c, showUp, cac, optOut, signal };
  }

  function getSummary() {
    const camps = state.campaigns.map(enrichCampaign);
    const totalSpend = camps.reduce((a, b) => a + b.spend, 0);
    const totalHolds = camps.reduce((a, b) => a + b.holds, 0);
    const visitors = state.totalsOverride.visitors;
    const registrants = state.totalsOverride.registrants;
    const identified = state.totalsOverride.identified;
    const blendedCac = visitors > 0 ? +(totalSpend / visitors).toFixed(2) : 0;
    const showUpRate = registrants > 0 ? +(visitors / registrants * 100).toFixed(1) : 0;
    return {
      camps, totalSpend, totalHolds, visitors, registrants, identified,
      blendedCac, showUpRate,
      budget: state.totalsOverride.budget,
      reserve: state.totalsOverride.budget - totalSpend,
      regGoal: state.totalsOverride.regGoal,
      visGoal: state.totalsOverride.visGoal
    };
  }

  function renderAll() {
    const s = getSummary();
    renderKpis(s);
    renderCharts(s);
    renderCampaignTable(s);
    renderBetsTable();
    renderExecutionControls(s);
    renderTasksTable();
    updateSimulator();
  }

  function renderKpis(s) {
    const gap = s.visitors - s.visGoal;
    document.getElementById("kpiGrid").innerHTML = `
      <div class="kpi-card">
        <div class="kpi-label">Verified Visitors</div>
        <div class="kpi-val">${s.visitors.toLocaleString("en-IN")}</div>
        <div class="kpi-sub">Goal: ${s.visGoal.toLocaleString("en-IN")} (${gap >= 0 ? "+" : ""}${gap})</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">External Registrants</div>
        <div class="kpi-val">${s.registrants.toLocaleString("en-IN")}</div>
        <div class="kpi-sub">Goal: ${s.regGoal.toLocaleString("en-IN")} | Show-Up: ${s.showUpRate}%</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Marketing Spend</div>
        <div class="kpi-val">₹${s.totalSpend.toLocaleString("en-IN")}</div>
        <div class="kpi-sub">Reserve: ₹${s.reserve.toLocaleString("en-IN")} of ₹${s.budget.toLocaleString("en-IN")}</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Blended CAC</div>
        <div class="kpi-val">₹${s.blendedCac.toFixed(2)}</div>
        <div class="kpi-sub">2026 Stretch Target: ₹103.95</div>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Gate Holds</div>
        <div class="kpi-val" style="color:var(--red);">${s.totalHolds}</div>
        <div class="kpi-sub">Denied / unverified external scans</div>
      </div>
    `;
  }

  function renderCharts(s) {
    Object.values(charts).forEach(ch => ch && ch.destroy());

    charts.funnel = new Chart(document.getElementById("funnelChart"), {
      type: "bar",
      data: {
        labels: ["Identified External", "Registrants", "Verified Visitors"],
        datasets: [{
          label: "Distinct External People",
          data: [s.identified, s.registrants, s.visitors],
          backgroundColor: ["#727CF5", "#F2D377", "#6ECF9E"],
          borderRadius: 6
        }]
      },
      options: { indexAxis: "y", plugins: { legend: { display: false } }, scales: { x: { beginAtZero: true } } }
    });

    charts.pacing = new Chart(document.getElementById("pacingChart"), {
      type: "line",
      data: {
        labels: state.pacing.map(p => p.reg_date),
        datasets: [
          { label: "Cumulative Registrants", data: state.pacing.map(p => p.cum), borderColor: "#2E8B57", backgroundColor: "rgba(46,139,87,0.12)", fill: true, tension: 0.25 },
          { label: "2025 Cap (2,800)", data: state.pacing.map(() => 2800), borderColor: "#DC2626", borderDash: [6, 4], pointRadius: 0 }
        ]
      },
      options: { scales: { y: { beginAtZero: true, max: 3300 } } }
    });

    charts.scatter = new Chart(document.getElementById("scatterChart"), {
      type: "bubble",
      data: {
        datasets: s.camps.map(c => ({
          label: `${c.id} ${c.name}`,
          data: [{ x: c.cac, y: c.showUp, r: Math.max(7, Math.sqrt(c.visitors) * 0.9) }],
          backgroundColor: c.signal === "Scale" ? "#2E8B57" : c.signal === "Stop / Cut" ? "#DC2626" : "#C99700"
        }))
      },
      options: {
        scales: {
          x: { title: { display: true, text: "CAC (₹ / Verified Visitor)" }, beginAtZero: true },
          y: { title: { display: true, text: "Show-Up Rate (%)" }, min: 40, max: 100 }
        }
      }
    });
  }

  function badgeHtml(signal) {
    const cls = signal === "Scale" ? "badge-scale" : signal === "Stop / Cut" ? "badge-stop" : "badge-opt";
    return `<span class="badge ${cls}">${signal}</span>`;
  }

  function renderCampaignTable(s) {
    const tbody = document.querySelector("#campaignTable tbody");
    tbody.innerHTML = s.camps.map(c => `
      <tr>
        <td><strong>${c.id}</strong></td>
        <td>${c.name}</td>
        <td>${c.owner}</td>
        <td>${c.identified}</td>
        <td>${c.registrants}</td>
        <td><strong>${c.visitors}</strong></td>
        <td>${c.showUp}%</td>
        <td>₹${c.spend.toLocaleString("en-IN")}</td>
        <td><strong>₹${c.cac.toFixed(2)}</strong></td>
        <td>${c.holds}</td>
        <td>${c.optOut}%</td>
        <td>${badgeHtml(c.signal)}</td>
      </tr>
    `).join("");
  }

  function renderBetsTable() {
    document.getElementById("betsTableBody").innerHTML = STRATEGY_BETS.map(b => `
      <tr>
        <td>#${b.rank}</td>
        <td><strong>${b.id}</strong> — ${b.name}</td>
        <td><strong>${b.ice.toFixed(2)}</strong></td>
        <td>${b.base}</td>
        <td>${b.stretch}</td>
        <td>${b.scale}</td>
        <td>${b.stop}</td>
      </tr>
    `).join("");
  }

  function updateSimulator() {
    const b1 = +document.getElementById("slB1").value;
    const b2 = +document.getElementById("slB2").value;
    const b4 = +document.getElementById("slB4").value;
    const b3 = +document.getElementById("slB3").value;
    const b5 = +document.getElementById("slB5").value;
    ["B1","B2","B4","B3","B5"].forEach((k, i) => {
      document.getElementById("val" + k).textContent = [b1,b2,b4,b3,b5][i].toLocaleString("en-IN");
    });

    const incVis = Math.floor(b1 / 105.5) + Math.floor(b2 / 90.2) + Math.floor(b4 / 116.9) + Math.floor(b3 / 156.8) + Math.floor(b5 / 137.0);
    const retainedBase = 2050 - 175 - 135;
    const projTotal = retainedBase + incVis;
    const simSpend = (274000 - 96000) + b1 + b2 + b4 + b3 + b5;
    const projCac = projTotal > 0 ? simSpend / projTotal : 0;

    document.getElementById("simKpis").innerHTML = `
      <div class="kpi-card"><div class="kpi-label">Projected 2026 Visitors</div><div class="kpi-val" style="color:var(--green);">${projTotal.toLocaleString("en-IN")}</div><div class="kpi-sub">+${projTotal - 2050} vs 2025</div></div>
      <div class="kpi-card"><div class="kpi-label">Total Simulated Spend</div><div class="kpi-val">₹${simSpend.toLocaleString("en-IN")}</div><div class="kpi-sub">₹${(300000 - simSpend).toLocaleString("en-IN")} vs ₹3L cap</div></div>
      <div class="kpi-card"><div class="kpi-label">Projected Blended CAC</div><div class="kpi-val">₹${projCac.toFixed(2)}</div><div class="kpi-sub">2025 Baseline: ₹133.66</div></div>
    `;
  }

  // ---------------------------------------------------------------------------
  // 3. Execution Manager (Campaign Edits + Task CRUD)
  // ---------------------------------------------------------------------------
  function renderExecutionControls(s) {
    const sel = document.getElementById("editCampSelect");
    const prev = sel.value;
    sel.innerHTML = s.camps.map(c => `<option value="${c.id}">${c.id} — ${c.name}</option>`).join("");
    if (prev) sel.value = prev;
    populateCampEditor();

    const tSel = document.getElementById("newTaskCamp");
    tSel.innerHTML = `<option value="ALL">ALL</option>` + s.camps.map(c => `<option value="${c.id}">${c.id} — ${c.name}</option>`).join("");
  }

  function populateCampEditor() {
    const cid = document.getElementById("editCampSelect").value;
    const c = getSummary().camps.find(x => x.id === cid);
    if (!c) return;
    document.getElementById("editCampSpend").value = c.spend;
    document.getElementById("editCampSignal").value = c.signal;
  }

  function saveCampaignEdit() {
    const cid = document.getElementById("editCampSelect").value;
    const newSpend = Math.max(0, Number(document.getElementById("editCampSpend").value) || 0);
    const newSignal = document.getElementById("editCampSignal").value;
    const target = state.campaigns.find(x => x.id === cid);
    if (target) {
      target.spend = newSpend;
      target.signalOverride = newSignal;
      saveState();
      renderAll();
    }
  }

  function renderTasksTable() {
    document.getElementById("tasksTableBody").innerHTML = state.tasks.map((t, idx) => `
      <tr>
        <td><strong>${t.id}</strong></td>
        <td>${t.title}</td>
        <td>${t.camp}</td>
        <td>${t.owner}</td>
        <td>${t.due}</td>
        <td>${t.prio}</td>
        <td>
          <select onchange="updateTaskStatus(${idx}, this.value)">
            ${["Open","In Progress","Blocked","Done"].map(st => `<option ${t.status===st?"selected":""}>${st}</option>`).join("")}
          </select>
        </td>
        <td><button class="btn" onclick="deleteTask(${idx})">Delete</button></td>
      </tr>
    `).join("");
  }

  function addManualTask() {
    const title = document.getElementById("newTaskTitle").value.trim();
    if (!title) return;
    state.tasks.push({
      id: `TSK-${String(state.tasks.length + 1).padStart(2, "0")}`,
      title,
      camp: document.getElementById("newTaskCamp").value,
      owner: document.getElementById("newTaskOwner").value,
      due: document.getElementById("newTaskDue").value,
      prio: document.getElementById("newTaskPrio").value,
      status: "Open"
    });
    document.getElementById("newTaskTitle").value = "";
    saveState();
    renderTasksTable();
  }

  function updateTaskStatus(idx, val) {
    state.tasks[idx].status = val;
    saveState();
  }

  function deleteTask(idx) {
    state.tasks.splice(idx, 1);
    saveState();
    renderTasksTable();
  }

  // ---------------------------------------------------------------------------
  // 4. Embedded Growth Analyst (Zero API Key, Live Grounding + Memory)
  // ---------------------------------------------------------------------------
  const UNSUPPORTED = [
    ["sponsor", "sponsorship revenue or sponsor pipeline"],
    ["weather", "weather conditions during the festival"],
    ["age", "attendee age or demographic breakdown"],
    ["gender", "attendee gender breakdown"],
    ["nps", "post-event NPS or satisfaction scores"],
    ["ticket price", "ticket pricing or revenue per ticket"],
    ["revenue", "ticket or sponsorship revenue"]
  ];

  function addMsg(role, text) {
    const box = document.getElementById("chatBox");
    const div = document.createElement("div");
    div.className = "msg " + (role === "user" ? "msg-user" : "msg-bot");
    div.textContent = text;
    box.appendChild(div);
    box.scrollTop = box.scrollHeight;
  }

  function findCampaignInQuery(q, camps) {
    for (const c of camps) {
      if (q.includes(c.id.toLowerCase()) || q.includes(c.name.toLowerCase())) return c;
    }
    if (/\b(it|its|this|that|them)\b/.test(q) && chatContext.lastCampaignId) {
      return camps.find(c => c.id === chatContext.lastCampaignId) || null;
    }
    return null;
  }

  function analyzeQuery(raw) {
    const q = raw.toLowerCase().trim();
    const s = getSummary();
    pendingTask = null;
    document.getElementById("confirmBox").style.display = "none";

    // 1. Honest Uncertainty Handling
    for (const [kw, label] of UNSUPPORTED) {
      if (q.includes(kw)) {
        return `Insufficient Data: The Attendee Acquisition dataset does not contain ${label}. Available tables cover Campaigns, Daily Marketing (spend, clicks, impressions), People, Interest & Engagement, Registrations, Registration History, and Check-ins. I cannot verify or estimate ${label} from the provided records.`;
      }
    }

    // 2. Task Creation Intent
    if (/(create|add|make|assign)\s+(a\s+)?task/.test(q)) {
      const c = findCampaignInQuery(q, s.camps);
      pendingTask = {
        title: c ? `Optimize / review ${c.name} (${c.id}) based on live diagnosis` : "Follow-up growth action item",
        camp: c ? c.id : "ALL",
        owner: c ? c.owner : "Meera Iyer",
        due: "2026-03-15",
        prio: "High",
        status: "Open"
      };
      showPendingTask();
      return `I drafted a trackable task for ${pendingTask.camp} assigned to ${pendingTask.owner}. Click "Confirm & Add Task" below to save it to the Execution Manager.`;
    }

    // 3. Specific Campaign Diagnosis
    const camp = findCampaignInQuery(q, s.camps);
    if (camp && !/(compare|all campaigns|rank|best|worst)/.test(q)) {
      chatContext.lastCampaignId = camp.id;
      let rec = `Strong unit economics vs blended CAC (₹${s.blendedCac}). Eligible to scale within guardrails.`;
      if (camp.cac > 200) {
        rec = `CAC (₹${camp.cac}) exceeds the ₹150 stop threshold and blended average (₹${s.blendedCac}). Cut/trim spend and reallocate to C04 or C05.`;
        pendingTask = {
          title: `Review and trim high-CAC spend on ${camp.name} (${camp.id})`,
          camp: camp.id,
          owner: camp.owner,
          due: "2026-03-01",
          prio: "High",
          status: "Open"
        };
        showPendingTask();
      } else if (camp.holds >= 15) {
        rec = `${camp.holds} attendees were held at the gate. Deploy 48h pre-verified QR ID uploads to convert them.`;
      }
      return `Live Diagnosis: ${camp.name} (${camp.id})\n• Owner: ${camp.owner} | Signal: ${camp.signal}\n• Funnel: ${camp.identified} identified → ${camp.registrants} registrants → ${camp.visitors} verified visitors (${camp.showUp}% show-up)\n• Spend: ₹${camp.spend.toLocaleString("en-IN")} | CAC: ₹${camp.cac}/visitor | Gate Holds: ${camp.holds} | Opt-Out: ${camp.optOut}%\n• Recommendation: ${rec}`;
    }

    // 4. Bottlenecks / Leaks
    if (/(bottleneck|leak|problem|issue|why|drop|gate|hold|cap)/.test(q)) {
      const worstCac = [...s.camps].sort((a,b) => b.cac - a.cac)[0];
      const worstShow = [...s.camps].sort((a,b) => a.showUp - b.showUp)[0];
      const topHolds = [...s.camps].sort((a,b) => b.holds - a.holds)[0];
      chatContext.lastCampaignId = worstCac.id;
      return `Key Funnel Bottlenecks (Live Data):\n1. Registration Cap: Registrants plateaued at ${s.registrants.toLocaleString("en-IN")} vs revised goal of ${s.regGoal.toLocaleString("en-IN")}.\n2. High-CAC Waste: ${worstCac.id} (${worstCac.name}) has the highest CAC at ₹${worstCac.cac}/visitor (vs blended ₹${s.blendedCac}).\n3. Show-Up Leakage: ${worstShow.id} (${worstShow.name}) converts only ${worstShow.showUp}% of registrants.\n4. Gate Holds: ${s.totalHolds} external check-ins were denied/unverified, concentrated in ${topHolds.id} (${topHolds.holds} holds).`;
    }

    // 5. Compare / Rank / Best / Worst
    if (/(compare|rank|best|worst|scale|cut|stop|recommend)/.test(q)) {
      const ranked = [...s.camps].sort((a,b) => a.cac - b.cac);
      chatContext.lastCampaignId = ranked[0].id;
      const lines = ranked.map(c => `• ${c.id} (${c.name}): ₹${c.cac} CAC | ${c.visitors} visitors | ${c.showUp}% show-up | ${c.signal}`);
      return `Live Campaign Efficiency Ranking (Lowest to Highest CAC):\n${lines.join("\n")}\n\nAction: Scale ${ranked[0].id} (${ranked[0].name}) and cut/trim ${ranked[ranked.length-1].id} (${ranked[ranked.length-1].name}).`;
    }

    // 6. Targets / Budget / Summary
    if (/(target|goal|budget|spend|cac|summary|overview|actual)/.test(q)) {
      return `Live Performance vs Plan:\n• Verified Visitors: ${s.visitors.toLocaleString("en-IN")} / ${s.visGoal.toLocaleString("en-IN")}\n• External Registrants: ${s.registrants.toLocaleString("en-IN")} / ${s.regGoal.toLocaleString("en-IN")}\n• Marketing Spend: ₹${s.totalSpend.toLocaleString("en-IN")} / ₹${s.budget.toLocaleString("en-IN")} (Reserve: ₹${s.reserve.toLocaleString("en-IN")})\n• Blended CAC: ₹${s.blendedCac} | Show-Up Rate: ${s.showUpRate}%`;
    }

    // 7. 2026 Strategy / Bets
    if (/(2026|bet|strategy|stretch|base|ice)/.test(q)) {
      const lines = STRATEGY_BETS.map(b => `• ${b.id} ${b.name} (ICE ${b.ice}): Base ${b.base} | Stretch ${b.stretch}`);
      return `2026 Growth Strategy (Model Assumptions — Distinct from 2025 Actuals):\n• Base Target: 2,491 visitors (+21.5% YoY) | Stretch Target: 2,886 visitors (+40.8% YoY)\n${lines.join("\n")}`;
    }

    return `I can diagnose live campaign metrics, compare CAC/show-up rates, explain bottlenecks, review 2026 bets, or create execution tasks. Try asking: "Diagnose C03", "Compare all campaigns by CAC", or "What are the biggest bottlenecks?"`;
  }

  function showPendingTask() {
    if (!pendingTask) return;
    document.getElementById("confirmText").innerHTML = `<strong>Proposed Task:</strong> ${pendingTask.title} (${pendingTask.camp} — Owner: ${pendingTask.owner})`;
    document.getElementById("confirmBox").style.display = "flex";
  }

  function confirmPendingTask() {
    if (!pendingTask) return;
    const id = `TSK-${String(state.tasks.length + 1).padStart(2, "0")}`;
    state.tasks.push({ id, ...pendingTask });
    saveState();
    renderTasksTable();
    addMsg("bot", `Added task ${id}: "${pendingTask.title}" to the Execution Manager.`);
    pendingTask = null;
    document.getElementById("confirmBox").style.display = "none";
  }

  function dismissPendingTask() {
    pendingTask = null;
    document.getElementById("confirmBox").style.display = "none";
  }

  function handleChat() {
    const input = document.getElementById("chatInput");
    const text = input.value.trim();
    if (!text) return;
    input.value = "";
    addMsg("user", text);
    addMsg("bot", analyzeQuery(text));
  }

  function sendQuick(text) {
    addMsg("user", text);
    addMsg("bot", analyzeQuery(text));
  }

  // ---------------------------------------------------------------------------
  // 5. Browser-Side .xlsx Upload (Live Recalculation with SheetJS)
  // ---------------------------------------------------------------------------
  document.getElementById("xlsxUpload").addEventListener("change", async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    const buf = await file.arrayBuffer();
    const wb = XLSX.read(buf, { type: "array" });

    const dedupe = (rows, key) => {
      const seen = new Set();
      return rows.filter(r => {
        if (!r[key] || seen.has(r[key])) return false;
        seen.add(r[key]);
        return true;
      });
    };

    const daily = dedupe(XLSX.utils.sheet_to_json(wb.Sheets["Daily Marketing"] || {}), "activity_id");
    const people = dedupe(XLSX.utils.sheet_to_json(wb.Sheets["People"] || {}), "person_id");
    const regs = dedupe(XLSX.utils.sheet_to_json(wb.Sheets["Registrations"] || {}), "registration_id");
    const checkins = dedupe(XLSX.utils.sheet_to_json(wb.Sheets["Check-ins"] || {}), "event_id");
    const campaigns = XLSX.utils.sheet_to_json(wb.Sheets["Campaigns"] || {});

    const extIds = new Set(people.filter(p => p.person_type === "external").map(p => p.person_id));
    const extRegs = regs.filter(r => extIds.has(r.person_id));
    const extChk = checkins.filter(c => extIds.has(c.person_id));
    const verified = extChk.filter(c => c.result === "admitted" && c.verification === "verified");
    const holds = extChk.filter(c => c.result !== "admitted" || c.verification !== "verified");

    state.campaigns = campaigns.map(c => {
      const cid = c.campaign_id;
      return {
        id: cid,
        name: c.campaign_name,
        owner: c.owner_name,
        identified: new Set(people.filter(p => p.person_type === "external" && p.first_campaign_id === cid).map(p => p.person_id)).size,
        registrants: new Set(extRegs.filter(r => r.campaign_id === cid).map(r => r.person_id)).size,
        visitors: new Set(verified.filter(v => v.campaign_id === cid).map(v => v.person_id)).size,
        spend: daily.filter(d => d.campaign_id === cid).reduce((a, b) => a + (Number(b.marketing_spend_inr) || 0), 0),
        holds: new Set(holds.filter(h => h.campaign_id === cid).map(h => h.person_id)).size,
        emails: 100,
        optOuts: 0,
        signalOverride: null
      };
    });

    state.totalsOverride.identified = extIds.size;
    state.totalsOverride.registrants = new Set(extRegs.map(r => r.person_id)).size;
    state.totalsOverride.visitors = new Set(verified.map(v => v.person_id)).size;

    saveState();
    renderAll();
    addMsg("bot", `Loaded "${file.name}" and recalculated all live metrics (${state.totalsOverride.visitors} verified visitors).`);
  });

  // ---------------------------------------------------------------------------
  // 6. Tab Navigation & Init
  // ---------------------------------------------------------------------------
  function switchTab(id, btn) {
    document.querySelectorAll(".tab-panel").forEach(p => p.classList.remove("active"));
    document.querySelectorAll(".tab-btn").forEach(b => b.classList.remove("active"));
    document.getElementById("tab-" + id).classList.add("active");
    btn.classList.add("active");
  }

  addMsg("bot", "Ready. Connected to live deduplicated CampusFest data and the Execution Manager. Ask me to diagnose bottlenecks, compare campaign CAC, check 2026 bets, or draft an action item.");
  renderAll();
</script>
</body>
</html>
