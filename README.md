# CampusFest Growth Command Center (Challenge A: Attendee Growth)

[![Open Live Web App](https://img.shields.io/badge/Live%20Web%20App-Launch%20Dashboard-2E8B57?style=for-the-badge&logo=streamlit&logoColor=white)](https://your-app-name.streamlit.app)

> **Live Demo:** [https://your-app-name.streamlit.app](https://your-app-name.streamlit.app) 

An interactive growth analytics dashboard, campaign & task execution manager, and embedded Growth Analyst built for **CampusFest** (Challenge A: Attendee Growth).

---

## 1. Executive Summary & Growth Thesis

In CampusFest 2025, external attendance reached **2,050 verified visitors** against a revised goal of **2,200**, despite **2,800 external registrations** and **₹2,74,000** in net deduplicated marketing spend (blended CAC: **₹133.66/visitor**).

Three structural leaks drove the shortfall:
1. **Unupdated Registration Cap:** Registrations plateaued at exactly 2,800 on 10 April 2025 (matching the launch plan cap rather than the revised 3,200 goal).
2. **High-CAC Paid Media Waste:** Paid Social (`C02`) and Creator Partners (`C03`) absorbed over half of attributed spend while delivering ~41% no-show rates and high opt-out rates.
3. **Gate Verification Friction:** 80 external check-ins were denied (50) or left pending/unverified (30) at the gate.

**2026 Strategy Targets (Model Assumptions):**
- **Base Case:** **2,491 verified attendees** (+21.5% YoY) on flat spend by removing the registration ceiling and reallocating ₹96,000 from `C03` (100% cut) and `C02` (40% trim) into student-led channels.
- **Stretch Case:** **2,886 verified attendees** (+40.8% YoY) by deploying the remaining reserve into College Contingent Bundles (`BET-1`) and Tiered Squad Referrals (`BET-2`), bringing blended CAC down toward **₹103.95**.

---

## 2. Data Sources, Hygiene & Calculations

All baseline metrics are computed dynamically from `data/Attendee Dataset.xlsx` (11 sheets covering 15 Jan – 20 Apr 2025 in `Asia/Kolkata`).

### Deduplication & Filtering Rules
- **Deduplication by Stable ID:** Removes 2 duplicate rows in `Daily Marketing` (`activity_id`), 4 in `Registration History` (`history_id`), and 20 in `Check-ins` (`event_id`).
- **External Audience Filter:** Excludes 60 non-external records (`40 internal`, `10 staff`, `10 test`) from `People` (`3,625` distinct external people retained).
- **Verified Attendance Definition:** Distinct `person_id` in `Check-ins` where `person_type == "external"`, `result == "admitted"`, and `verification == "verified"` (`2,050` visitors).
- **Point-in-Time Snapshots:** The sidebar date slider enforces strict `<= end_of_day` filtering across all tables so no future outcomes leak into earlier snapshots.

### Core Formulas
- **Registration Rate:** `Distinct External Registrants / Distinct Identified External People`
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
| 5 | BET-5 | 24h WhatsApp/SMS Nudges | 7.25 | ₹10,000 → +56 | ₹10,000 → +73 | Scale > 4% lift / Stop > 5% opt-out |

---

## 4. Architecture & Embedded Growth Analyst (Zero API Key)

The embedded Growth Analyst runs **100% locally** with no external API keys or paid subscriptions:
- **Live Data Grounding:** Queries the live deduplicated `pandas` snapshot and any campaign spend/status overrides saved in `workspace_state.json`.
- **Follow-Up Memory:** Tracks the last discussed campaign in session context so follow-ups like *"Create a task for it"* resolve accurately.
- **Insight-to-Action Workflow:** Drafts structured tasks with owner and campaign linkage, requiring explicit user confirmation before persisting to the Execution Manager.
- **Honest Uncertainty Handling:** Detects unsupported topics (e.g., sponsorship revenue, attendee demographics, weather, NPS) and explicitly states what the source tables do and do not contain.

---

## 5. Setup & Running Locally

### Prerequisites
- Python 3.10+

### Installation
```bash
git clone <your-repo-url>
cd campusfest-growth-center
pip install -r requirements.txt
