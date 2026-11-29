# CampusFest Growth Command Center (Challenge A: Attendee Growth)

[![Open Live Web App](https://img.shields.io/badge/Live%20Web%20App-Launch%20Dashboard-2E8B57?style=for-the-badge&logo=githubpages&logoColor=white)](https://<your-username>.github.io/<your-repo-name>/)

> **Live Web App:** [https://<your-username>.github.io/<your-repo-name>/](https://<your-username>.github.io/<your-repo-name>/)  
> *(Runs 100% in the browser — zero API key, zero backend setup, preloaded with the deduplicated CampusFest 2025 dataset.)*

An interactive growth analytics dashboard, campaign & task execution manager, and embedded zero-API-key Growth Analyst built for **CampusFest** (Challenge A: Attendee Growth).

---

## 1. Executive Summary & Growth Thesis

In CampusFest 2025, external attendance reached **2,050 verified visitors** against a revised goal of **2,200**, despite **2,800 external registrations** and **₹2,74,000** in net deduplicated marketing spend (blended CAC: **₹133.66/visitor**).

Three structural leaks drove the shortfall:
1. **Unupdated Registration Cap:** Registrations plateaued at exactly 2,800 on 10 April 2025 (matching the initial launch plan cap rather than the revised 3,200 goal).
2. **High-CAC Paid Media Waste:** Paid Social (`C02`) and Creator Partners (`C03`) absorbed over half of attributed spend while delivering ~41% no-show rates and elevated email opt-outs.
3. **Gate Verification Friction:** 80 external check-ins in `C01` were denied (50) or left pending/unverified (30) at the gate.

**2026 Strategy Targets (Model Assumptions — Distinct from 2025 Actuals):**
- **Base Case:** **2,491 verified attendees** (+21.5% YoY) on flat spend by removing the registration ceiling and reallocating ₹96,000 from `C03` (100% cut) and `C02` (40% trim) into student-led channels.
- **Stretch Case:** **2,886 verified attendees** (+40.8% YoY) by deploying the remaining reserve into College Contingent Bundles (`BET-1`) and Tiered Squad Referrals (`BET-2`), bringing blended CAC down toward **₹103.95**.

---

## 2. Data Sources, Hygiene & Calculations

All baseline figures are derived from `Attendee Dataset.xlsx` (11 sheets covering 15 Jan – 20 Apr 2025 in `Asia/Kolkata`).

### Deduplication & Filtering Rules
- **Deduplication by Stable ID:** Removes 2 duplicate rows in `Daily Marketing` (`activity_id`), 4 in `Registration History` (`history_id`), and 20 in `Check-ins` (`event_id`).
- **External Audience Filter:** Excludes 60 non-external records (`40 internal`, `10 staff`, `10 test`) from `People`, retaining `3,625` distinct external people.
- **Verified Attendance Definition:** Distinct `person_id` in `Check-ins` where `person_type == "external"`, `result == "admitted"`, and `verification == "verified"` (`2,050` visitors).

### Core Formulas
- **Show-Up Rate:** `Distinct Verified External Visitors / Distinct External Registrants`
- **Blended / Channel CAC:** `Net Marketing Spend (INR) / Distinct Verified External Visitors`
- **Email Opt-Out Rate:** `Distinct External People Opted Out / Distinct External People Sent Nurture Email`

---

## 3. Prioritization Framework (Weighted ICE)

Initiatives are ranked using a **Weighted ICE Score**:

$$\text{Weighted ICE} = \frac{2 \times \text{Impact} + \text{Confidence} + \text{Ease}}{4}$$

| Rank | Bet ID | Initiative | ICE Score | Base Budget → Visitors | Stretch Budget → Visitors | Scale / Stop Thresholds |
| :--- | :--- | :--- | :---: | :---: | :---: | :--- |
| 1 | BET-1 | College Contingent Bundles (`C04`) | 8.88 | ₹35,000 → +295 | ₹50,000 → +474 | Scale < ₹105 CAC / Stop > ₹150 |
| 2 | BET-2 | Tiered Squad Referrals (`C05`) | 8.50 | ₹25,000 → +231 | ₹35,540 → +394 | Scale < ₹95 CAC / Stop > ₹140 |
| 3 | BET-4 | Search & Niche Communities (`C06`/`C07`) | 7.63 | ₹18,000 → +127 | ₹18,000 → +154 | Scale < ₹115 CAC / Stop > ₹165 |
| 4 | BET-3 | Pre-Verified Ambassador Passes (`C01`) | 7.38 | ₹8,000 → +42 | ₹8,000 → +51 | Scale < 10 holds / Stop > 40 unverified |
| 5 | BET-5 | 24h WhatsApp/SMS Nudges (`ALL`) | 7.25 | ₹10,000 → +56 | ₹10,000 → +73 | Scale > 4% lift / Stop > 5% opt-out |

---

## 4. Embedded Growth Analyst & Copilot (Zero API Key)

The embedded Growth Analyst runs **100% client-side in JavaScript** with no external API keys or paid subscriptions:
- **Live Data Grounding:** Reads directly from the live application state, reflecting any campaign spend/status edits or newly uploaded `.xlsx` files immediately.
- **Follow-Up Memory:** Tracks the last discussed campaign in session context so follow-ups like *"Diagnose C03"* → *"Create a task for it"* resolve accurately.
- **Insight-to-Action Workflow:** Drafts structured tasks with owner and campaign linkage, requiring explicit user confirmation before saving to the Execution Manager.
- **Honest Uncertainty Handling:** Detects out-of-scope questions (e.g., sponsorship revenue, attendee demographics, weather, NPS) and explicitly states what the source dataset does and does not contain.

---

## 5. Running Locally & Testing Live Data Changes

### Option A: Open Directly
1. Clone the repository and double-click `index.html` in any modern browser (Chrome, Edge, Safari, Firefox). No build step or server is required.

### Option B: Deploy on GitHub Pages
1. Push `index.html` and `README.md` to your repository.
2. Go to **Settings → Pages → Source: Deploy from a branch (`main` / `/root`) → Save**.

### Testing Live Updates & Copilot Behavior
1. **Modify Campaign Spend:** Go to **Tab 3 (Campaign & Task Execution)**, change the spend for any campaign (e.g., `C03`), and click **Save Campaign Update**. All KPI cards, charts, and Growth Analyst calculations update immediately and persist across reloads via `localStorage`.
2. **Upload Modified Dataset:** Click **Upload Modified .xlsx** in the top-right header to ingest a modified `Attendee Dataset.xlsx` directly in the browser via SheetJS and recalculate all metrics on the fly.
3. **Test Uncertainty & Follow-ups:** In **Tab 4 (Embedded Growth Analyst)**, test *"Diagnose C03"*, follow up with *"Create a task for it"*, and test *"What is our sponsorship revenue?"* to verify grounded refusal.

---

## 6. Tools Used & Known Limitations

### Stack
- **HTML5, CSS3, Vanilla JavaScript (ES6+)** — Single-file client-side web application.
- **Chart.js (v4.4.3)** — Interactive funnel, registration pacing, and CAC vs. show-up bubble charts.
- **SheetJS / xlsx (v0.18.5)** — Browser-side Excel (`.xlsx`) parsing and deduplication.
- **Browser `localStorage`** — Persistent state for campaign overrides and task management.

### Known Limitations
- **Attribution Model:** Uses first-touch campaign attribution (`first_campaign_id` / `campaign_id`) as supplied in the source tables; multi-touch attribution is not modeled.
- **Client-Side Persistence:** Edits persist per browser via `localStorage`. For multi-user team collaboration, connect the state layer to a shared database (e.g., Supabase or Firebase).
- **Deterministic Query Parser:** Because the copilot runs locally without an external LLM API, abstract open-ended queries outside campaign metrics, bottlenecks, strategy bets, and task execution will guide the user toward supported analytical commands.
