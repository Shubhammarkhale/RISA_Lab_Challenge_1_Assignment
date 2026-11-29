import json
import os
import re
from datetime import date, datetime
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# -----------------------------------------------------------------------------
# Page Configuration & Theme (Matched to Presentation Palette)
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="CampusFest Growth Command Center",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

PALETTE = {
    "bg": "#F5F3EE",
    "card": "#FFFFFF",
    "text": "#1E242B",
    "muted": "#5C6670",
    "green": "#2E8B57",
    "green_soft": "#6ECF9E",
    "amber": "#C99700",
    "amber_soft": "#F2D377",
    "indigo": "#4F46E5",
    "indigo_soft": "#727CF5",
    "red": "#DC2626",
    "border": "#E2DED5",
}

st.markdown(
    f"""
    <style>
        .stApp {{
            background-color: {PALETTE["bg"]};
            color: {PALETTE["text"]};
        }}
        [data-testid="stSidebar"] {{
            background-color: #ECE8DF;
            border-right: 1px solid {PALETTE["border"]};
        }}
        .metric-card {{
            background-color: {PALETTE["card"]};
            border: 1px solid {PALETTE["border"]};
            border-radius: 10px;
            padding: 16px 18px;
            box-shadow: 0 1px 3px rgba(0,0,0,0.04);
        }}
        .metric-label {{
            font-size: 0.82rem;
            color: {PALETTE["muted"]};
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }}
        .metric-value {{
            font-size: 1.75rem;
            font-weight: 700;
            color: {PALETTE["text"]};
            margin-top: 4px;
        }}
        .metric-sub {{
            font-size: 0.82rem;
            color: {PALETTE["muted"]};
            margin-top: 2px;
        }}
        .badge-scale {{
            background-color: #DCFCE7;
            color: #166534;
            padding: 2px 8px;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.78rem;
        }}
        .badge-change {{
            background-color: #FEF3C7;
            color: #92400E;
            padding: 2px 8px;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.78rem;
        }}
        .badge-stop {{
            background-color: #FEE2E2;
            color: #991B1B;
            padding: 2px 8px;
            border-radius: 999px;
            font-weight: 600;
            font-size: 0.78rem;
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

DEFAULT_DATA_PATH = os.path.join("data", "Attendee Dataset.xlsx")
FALLBACK_DATA_PATH = "Attendee Dataset.xlsx"
STATE_FILE = "workspace_state.json"

# 2026 Strategy Bets (from Growth Strategy Deck — explicitly marked as assumptions)
STRATEGY_BETS = [
    {
        "id": "BET-1",
        "name": "College Contingent Bundles",
        "channel_id": "C04",
        "impact": 9.5,
        "confidence": 9.0,
        "ease": 7.5,
        "ice_score": 8.88,
        "base_budget": 35000,
        "stretch_budget": 50000,
        "base_visitors": 295,
        "stretch_visitors": 474,
        "scale_rule": "CAC < ₹105 and >65% college commitment",
        "change_rule": "CAC ₹105–₹145 or 6–9 students/group",
        "stop_rule": "CAC > ₹150/visitor",
        "owner": "Meera Iyer",
    },
    {
        "id": "BET-2",
        "name": "Tiered Squad Referrals",
        "channel_id": "C05",
        "impact": 9.0,
        "confidence": 8.0,
        "ease": 8.0,
        "ice_score": 8.50,
        "base_budget": 25000,
        "stretch_budget": 35540,
        "base_visitors": 231,
        "stretch_visitors": 394,
        "scale_rule": ">0.35 extra friends/referrer and CAC < ₹95",
        "change_rule": "<10% reach 3-friend tier",
        "stop_rule": "CAC > ₹140 or >10% fake sign-ups",
        "owner": "Dev Malhotra",
    },
    {
        "id": "BET-4",
        "name": "Search & Niche Communities",
        "channel_id": "C06",
        "impact": 7.5,
        "confidence": 7.5,
        "ease": 8.0,
        "ice_score": 7.63,
        "base_budget": 18000,
        "stretch_budget": 18000,
        "base_visitors": 127,
        "stretch_visitors": 154,
        "scale_rule": "CAC < ₹115 with rising volume",
        "change_rule": "Search CPC increases >40%",
        "stop_rule": "CAC > ₹165/visitor",
        "owner": "Arjun Verma",
    },
    {
        "id": "BET-3",
        "name": "Pre-Verified Ambassador Passes",
        "channel_id": "C01",
        "impact": 6.0,
        "confidence": 8.5,
        "ease": 9.0,
        "ice_score": 7.38,
        "base_budget": 8000,
        "stretch_budget": 8000,
        "base_visitors": 42,
        "stretch_visitors": 51,
        "scale_rule": "<10 gate holds and <5% upload drop-off",
        "change_rule": "15%–25% ID upload drop-off",
        "stop_rule": ">40 unverified passes",
        "owner": "Meera Iyer",
    },
    {
        "id": "BET-5",
        "name": "24h WhatsApp/SMS Nudges",
        "channel_id": "ALL",
        "impact": 6.5,
        "confidence": 7.0,
        "ease": 9.0,
        "ice_score": 7.25,
        "base_budget": 10000,
        "stretch_budget": 10000,
        "base_visitors": 56,
        "stretch_visitors": 73,
        "scale_rule": ">4% show-up lift and <2% opt-out",
        "change_rule": "2%–5% opt-outs",
        "stop_rule": ">5% opt-outs",
        "owner": "Nisha Rao",
    },
]


# -----------------------------------------------------------------------------
# Data Loading, Deduplication & Persistence
# -----------------------------------------------------------------------------
def load_workspace_state() -> Dict[str, Any]:
    if os.path.exists(STATE_FILE):
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            pass
    return {
        "spend_overrides": {},
        "status_overrides": {},
        "tasks": [
            {
                "id": "TSK-01",
                "title": "Remove 2,800 backend registration cap before launch",
                "campaign_id": "ALL",
                "owner": "Arjun Verma",
                "deadline": "2026-02-15",
                "priority": "High",
                "status": "In Progress",
                "notes": "2025 registrations plateaued at 2,800 on 10 April.",
            },
            {
                "id": "TSK-02",
                "title": "Launch 48h pre-verified QR ID upload for C01 Ambassadors",
                "campaign_id": "C01",
                "owner": "Meera Iyer",
                "deadline": "2026-03-10",
                "priority": "High",
                "status": "Open",
                "notes": "Eliminates 80 gate holds observed in 2025 check-ins.",
            },
            {
                "id": "TSK-03",
                "title": "Pause Creator Partners (C03) and trim Paid Social (C02) by 40%",
                "campaign_id": "C03",
                "owner": "Nisha Rao",
                "deadline": "2026-02-20",
                "priority": "High",
                "status": "Open",
                "notes": "Reallocate ₹96,000 from high-CAC paid media to BET-1 & BET-2.",
            },
            {
                "id": "TSK-04",
                "title": "Sign 10+ student contingent MOUs across 45 partner colleges",
                "campaign_id": "C04",
                "owner": "Meera Iyer",
                "deadline": "2026-03-20",
                "priority": "High",
                "status": "Open",
                "notes": "Target >65% commitment at CAC < ₹105.",
            },
        ],
    }


def save_workspace_state(state: Dict[str, Any]) -> None:
    with open(STATE_FILE, "w", encoding="utf-8") as f:
        json.dump(state, f, indent=2)


@st.cache_data(show_spinner=False)
def load_excel_tables(file_source: Any) -> Dict[str, pd.DataFrame]:
    xls = pd.ExcelFile(file_source)
    tables = {
        "event": pd.read_excel(xls, "Event"),
        "targets": pd.read_excel(xls, "Targets"),
        "campaigns": pd.read_excel(xls, "Campaigns"),
        "daily": pd.read_excel(xls, "Daily Marketing"),
        "people": pd.read_excel(xls, "People"),
        "interest": pd.read_excel(xls, "Interest and Engagement"),
        "regs": pd.read_excel(xls, "Registrations"),
        "reg_hist": pd.read_excel(xls, "Registration History"),
        "checkins": pd.read_excel(xls, "Check-ins"),
    }

    # Parse timestamps safely
    tables["targets"]["effective_at"] = pd.to_datetime(tables["targets"]["effective_at"])
    tables["daily"]["activity_date"] = pd.to_datetime(tables["daily"]["activity_date"])
    tables["people"]["first_seen_at"] = pd.to_datetime(tables["people"]["first_seen_at"])
    tables["interest"]["occurred_at"] = pd.to_datetime(tables["interest"]["occurred_at"])
    tables["regs"]["registered_at"] = pd.to_datetime(tables["regs"]["registered_at"])
    tables["reg_hist"]["effective_at"] = pd.to_datetime(tables["reg_hist"]["effective_at"])
    tables["checkins"]["occurred_at"] = pd.to_datetime(tables["checkins"]["occurred_at"])
    return tables


def compute_snapshot(
    raw_tables: Dict[str, pd.DataFrame],
    as_of_date: date,
    spend_overrides: Dict[str, float],
    status_overrides: Dict[str, str],
) -> Dict[str, Any]:
    """
    Computes point-in-time metrics strictly up to end of `as_of_date` (23:59:59).
    Deduplicates by stable source IDs and filters verified external attendees.
    """
    cutoff = pd.Timestamp(datetime.combine(as_of_date, datetime.max.time()))

    # Deduplication audit
    daily_raw = raw_tables["daily"]
    reg_hist_raw = raw_tables["reg_hist"]
    checkins_raw = raw_tables["checkins"]

    audit = {
        "daily_dupes_removed": int(daily_raw.duplicated(subset=["activity_id"]).sum()),
        "reg_hist_dupes_removed": int(reg_hist_raw.duplicated(subset=["history_id"]).sum()),
        "checkins_dupes_removed": int(checkins_raw.duplicated(subset=["event_id"]).sum()),
    }

    daily = daily_raw.drop_duplicates(subset=["activity_id"])
    people = raw_tables["people"].drop_duplicates(subset=["person_id"])
    interest = raw_tables["interest"].drop_duplicates(subset=["interaction_id"])
    regs = raw_tables["regs"].drop_duplicates(subset=["registration_id"])
    reg_hist = reg_hist_raw.drop_duplicates(subset=["history_id"])
    checkins = checkins_raw.drop_duplicates(subset=["event_id"])
    campaigns = raw_tables["campaigns"].copy()
    targets = raw_tables["targets"].sort_values("effective_at")

    # Apply point-in-time cutoff (no future leakage)
    daily = daily[daily["activity_date"] <= cutoff]
    people = people[people["first_seen_at"] <= cutoff]
    interest = interest[interest["occurred_at"] <= cutoff]
    regs = regs[regs["registered_at"] <= cutoff]
    reg_hist = reg_hist[reg_hist["effective_at"] <= cutoff]
    checkins = checkins[checkins["occurred_at"] <= cutoff]

    # Active target version as of cutoff
    eligible_targets = targets[targets["effective_at"] <= cutoff]
    active_target = (
        eligible_targets.iloc[-1].to_dict()
        if not eligible_targets.empty
        else targets.iloc[0].to_dict()
    )

    # External people filter
    ext_people = people[people["person_type"] == "external"]
    ext_ids = set(ext_people["person_id"])
    audit["non_external_excluded"] = int(len(people) - len(ext_people))

    ext_regs = regs[regs["person_id"].isin(ext_ids)]
    ext_checkins = checkins[checkins["person_id"].isin(ext_ids)]
    verified_ext_checkins = ext_checkins[
        (ext_checkins["result"] == "admitted") & (ext_checkins["verification"] == "verified")
    ]
    gate_holds = ext_checkins[
        (ext_checkins["result"] != "admitted") | (ext_checkins["verification"] != "verified")
    ]

    # Latest registration status per registration_id as of cutoff
    latest_reg_status = (
        reg_hist.sort_values("effective_at")
        .drop_duplicates(subset=["registration_id"], keep="last")
    )
    latest_ext_status = latest_reg_status[latest_reg_status["person_id"].isin(ext_ids)]

    # Build campaign-level summary
    rows = []
    for _, c in campaigns.iterrows():
        cid = c["campaign_id"]
        c_daily = daily[daily["campaign_id"] == cid]
        c_people = ext_people[ext_people["first_campaign_id"] == cid]
        c_regs = ext_regs[ext_regs["campaign_id"] == cid]
        c_ver = verified_ext_checkins[verified_ext_checkins["campaign_id"] == cid]
        c_holds = gate_holds[gate_holds["campaign_id"] == cid]
        c_int = interest[(interest["campaign_id"] == cid) & (interest["person_id"].isin(ext_ids))]

        base_spend = float(c_daily["marketing_spend_inr"].sum())
        spend = float(spend_overrides.get(cid, base_spend))

        impressions = int(c_daily["impressions"].sum())
        clicks = int(c_daily["clicks"].sum())
        identified = int(c_people["person_id"].nunique())
        registrants = int(c_regs["person_id"].nunique())
        visitors = int(c_ver["person_id"].nunique())
        holds = int(c_holds["person_id"].nunique())

        emails_sent = int(c_int[c_int["event_type"] == "nurture_email_sent"]["person_id"].nunique())
        opt_outs = int(c_int[c_int["event_type"] == "opted_out"]["person_id"].nunique())
        opt_out_rate = (opt_outs / emails_sent * 100.0) if emails_sent > 0 else 0.0

        reg_rate = (registrants / identified * 100.0) if identified > 0 else 0.0
        show_up_rate = (visitors / registrants * 100.0) if registrants > 0 else 0.0
        cac = (spend / visitors) if visitors > 0 else np.nan
        cpr = (spend / registrants) if registrants > 0 else np.nan

        # Decision signal based on presentation thresholds
        if status_overrides.get(cid):
            signal = status_overrides[cid]
        elif pd.notna(cac) and cac > 200:
            signal = "Stop / Cut"
        elif pd.notna(cac) and cac <= 115 and show_up_rate >= 75:
            signal = "Scale"
        else:
            signal = "Optimize"

        rows.append(
            {
                "campaign_id": cid,
                "campaign_name": c["campaign_name"],
                "channel": c["channel"],
                "owner_name": c["owner_name"],
                "impressions": impressions,
                "clicks": clicks,
                "identified_people": identified,
                "registrants": registrants,
                "verified_visitors": visitors,
                "gate_holds": holds,
                "spend_inr": spend,
                "base_spend_inr": base_spend,
                "cac_inr": round(cac, 2) if pd.notna(cac) else 0.0,
                "cpr_inr": round(cpr, 2) if pd.notna(cpr) else 0.0,
                "reg_rate_pct": round(reg_rate, 1),
                "show_up_rate_pct": round(show_up_rate, 1),
                "opt_out_rate_pct": round(opt_out_rate, 1),
                "opt_outs": opt_outs,
                "signal": signal,
            }
        )

    camp_df = pd.DataFrame(rows)

    total_spend = float(camp_df["spend_inr"].sum())
    total_identified = int(ext_people["person_id"].nunique())
    total_registrants = int(ext_regs["person_id"].nunique())
    total_visitors = int(verified_ext_checkins["person_id"].nunique())
    total_holds = int(gate_holds["person_id"].nunique())
    blended_cac = round(total_spend / total_visitors, 2) if total_visitors > 0 else 0.0
    overall_show_up = round(total_visitors / total_registrants * 100.0, 1) if total_registrants > 0 else 0.0

    # Daily cumulative registrations for pacing chart
    if not ext_regs.empty:
        reg_daily = (
            ext_regs.assign(reg_date=ext_regs["registered_at"].dt.date)
            .groupby("reg_date")["person_id"]
            .nunique()
            .reset_index(name="new_registrants")
            .sort_values("reg_date")
        )
        reg_daily["cumulative_registrants"] = reg_daily["new_registrants"].cumsum()
    else:
        reg_daily = pd.DataFrame(columns=["reg_date", "new_registrants", "cumulative_registrants"])

    return {
        "as_of_date": as_of_date,
        "audit": audit,
        "active_target": active_target,
        "camp_df": camp_df,
        "reg_daily": reg_daily,
        "latest_ext_status": latest_ext_status,
        "totals": {
            "spend_inr": total_spend,
            "budget_inr": float(active_target["marketing_budget_inr"]),
            "budget_remaining_inr": float(active_target["marketing_budget_inr"]) - total_spend,
            "identified": total_identified,
            "identified_goal": int(active_target["identified_external_people_goal"]),
            "registrants": total_registrants,
            "registration_goal": int(active_target["registration_goal"]),
            "visitors": total_visitors,
            "visitors_goal": int(active_target["unique_external_visitors_goal"]),
            "gate_holds": total_holds,
            "blended_cac": blended_cac,
            "show_up_rate": overall_show_up,
        },
    }


# -----------------------------------------------------------------------------
# Local Analytical Growth Copilot (Zero API Key, Live Data + Follow-up Memory)
# -----------------------------------------------------------------------------
class LocalGrowthAnalyst:
    """
    Deterministic, data-grounded analytical copilot.
    Reads live snapshot metrics, workspace tasks, and 2026 strategy assumptions.
    Maintains short-term conversational memory for follow-ups and proposes
    confirmable execution tasks.
    """

    UNSUPPORTED_TOPICS = [
        ("sponsor", "sponsorship revenue or sponsor pipeline"),
        ("weather", "weather conditions during the festival"),
        ("email address", "personal contact details / email addresses"),
        ("phone", "personal phone numbers"),
        ("age", "attendee age or demographic breakdown"),
        ("gender", "attendee gender breakdown"),
        ("college name", "individual college names of attendees"),
        ("nps", "post-event NPS or satisfaction survey scores"),
        ("ticket price", "ticket pricing or revenue per ticket"),
        ("revenue", "ticket or sponsorship revenue"),
    ]

    def __init__(self, snapshot: Dict[str, Any], workspace: Dict[str, Any]):
        self.snap = snapshot
        self.ws = workspace
        self.df = snapshot["camp_df"]
        self.totals = snapshot["totals"]

    def _find_campaign(self, text: str, context: Dict[str, Any]) -> Optional[pd.Series]:
        q = text.lower()
        for _, row in self.df.iterrows():
            if (
                row["campaign_id"].lower() in q
                or row["campaign_name"].lower() in q
                or row["channel"].replace("_", " ").lower() in q
            ):
                return row
        # Follow-up pronoun resolution ("it", "its", "this campaign", "that channel")
        if any(w in q.split() for w in ["it", "its", "this", "that", "they", "them"]):
            last_cid = context.get("last_campaign_id")
            if last_cid:
                match = self.df[self.df["campaign_id"] == last_cid]
                if not match.empty:
                    return match.iloc[0]
        return None

    def answer(self, query: str, context: Dict[str, Any]) -> Tuple[str, Optional[Dict[str, Any]]]:
        q = query.lower().strip()
        proposed_task = None

        # 1. Honest Uncertainty / Out-of-Scope Check
        for kw, label in self.UNSUPPORTED_TOPICS:
            if kw in q:
                return (
                    f"**Insufficient Data:** The current Attendee Acquisition dataset does not contain **{label}**. "
                    f"Available source tables cover `Campaigns`, `Daily Marketing` (impressions, clicks, spend), "
                    f"`People` (person_type, first touch), `Interest and Engagement`, `Registrations`, `Registration History`, "
                    f"and `Check-ins` (admitted/denied/pending, verified/unverified). "
                    f"I cannot verify or estimate {label} from the provided records.",
                    None,
                )

        # 2. Task Creation Intent
        if any(p in q for p in ["create task", "add task", "make a task", "assign task", "turn this into a task"]):
            camp = self._find_campaign(q, context)
            cid = camp["campaign_id"] if camp is not None else "ALL"
            owner = camp["owner_name"] if camp is not None else "Meera Iyer"
            cname = camp["campaign_name"] if camp is not None else "Overall Campaign"
            proposed_task = {
                "title": f"Action item for {cname} ({cid}) based on live diagnosis",
                "campaign_id": cid,
                "owner": owner,
                "deadline": "2026-03-15",
                "priority": "High",
                "status": "Open",
                "notes": f"Generated from analyst query: '{query}'",
            }
            return (
                f"I've drafted a trackable task for **{cname} (`{cid}`)** assigned to **{owner}**. "
                f"Click **Confirm & Add Task** below to save it to the Execution Manager.",
                proposed_task,
            )

        # 3. Specific Campaign Deep-Dive (or Follow-up on Last Campaign)
        camp = self._find_campaign(q, context)
        if camp is not None and not any(w in q for w in ["compare", "all campaigns", "best", "worst", "rank"]):
            context["last_campaign_id"] = camp["campaign_id"]
            cid = camp["campaign_id"]
            verdict = camp["signal"]
            diag = (
                f"### Live Diagnosis: {camp['campaign_name']} (`{cid}`)\n"
                f"* **Owner:** {camp['owner_name']} | **Status Signal:** `{verdict}`\n"
                f"* **Funnel (as of {self.snap['as_of_date']}):** {camp['identified_people']:,} identified → "
                f"{camp['registrants']:,} registrants ({camp['reg_rate_pct']}%) → "
                f"**{camp['verified_visitors']:,} verified visitors** ({camp['show_up_rate_pct']}% show-up)\n"
                f"* **Efficiency:** Spend **₹{camp['spend_inr']:,.0f}** | CAC **₹{camp['cac_inr']:,.2f}/visitor** | "
                f"Cost/Reg **₹{camp['cpr_inr']:,.2f}**\n"
                f"* **Friction Signals:** {camp['gate_holds']} gate holds | {camp['opt_outs']} email opt-outs ({camp['opt_out_rate_pct']}%)\n"
            )
            if camp["cac_inr"] > 200:
                diag += (
                    f"\n**Recommendation (Data-Backed):** CAC (₹{camp['cac_inr']:,.2f}) is well above the ₹150 stop threshold "
                    f"and blended average (₹{self.totals['blended_cac']:,.2f}). Cut or trim spend and reallocate to "
                    f"College Partnerships (`C04`) or Student Referrals (`C05`)."
                )
                proposed_task = {
                    "title": f"Review and trim high-CAC spend on {camp['campaign_name']} ({cid})",
                    "campaign_id": cid,
                    "owner": camp["owner_name"],
                    "deadline": "2026-03-01",
                    "priority": "High",
                    "status": "Open",
                    "notes": f"Live CAC is ₹{camp['cac_inr']:,.2f} with {camp['show_up_rate_pct']}% show-up.",
                }
            elif camp["gate_holds"] >= 15:
                diag += (
                    f"\n**Recommendation (Data-Backed):** {camp['gate_holds']} attendees were held at the gate. "
                    f"Deploy 48-hour pre-verified QR ID uploads to convert these into verified visitors."
                )
            else:
                diag += (
                    f"\n**Recommendation (Data-Backed):** Strong unit economics relative to blended CAC "
                    f"(₹{self.totals['blended_cac']:,.2f}). Eligible to scale within budget guardrails."
                )
            return diag, proposed_task

        # 4. Bottlenecks / Leaks / Gate Holds / Cap Diagnosis
        if any(w in q for w in ["bottleneck", "leak", "problem", "issue", "why", "drop", "gate", "hold", "cap"]):
            worst_cac = self.df.sort_values("cac_inr", ascending=False).iloc[0]
            worst_show = self.df.sort_values("show_up_rate_pct", ascending=True).iloc[0]
            top_holds = self.df.sort_values("gate_holds", ascending=False).iloc[0]
            context["last_campaign_id"] = worst_cac["campaign_id"]
            return (
                f"### Key Funnel Bottlenecks (Sourced Data as of {self.snap['as_of_date']})\n"
                f"1. **Registration Ceiling:** Registrations hit **{self.totals['registrants']:,}** against the revised goal of "
                f"**{self.totals['registration_goal']:,}** (plateaued at 2,800 on 10 Apr 2025 — indicating an unupdated launch cap).\n"
                f"2. **High-CAC Spend Waste:** `{worst_cac['campaign_id']}` ({worst_cac['campaign_name']}) has the highest CAC at "
                f"**₹{worst_cac['cac_inr']:,.2f}/visitor** (vs blended ₹{self.totals['blended_cac']:,.2f}).\n"
                f"3. **Show-Up Leakage:** `{worst_show['campaign_id']}` ({worst_show['campaign_name']}) converts only "
                f"**{worst_show['show_up_rate_pct']}%** of registrants to verified visitors.\n"
                f"4. **Gate Verification Holds:** **{self.totals['gate_holds']}** total external check-ins were denied or left pending, "
                f"concentrated most heavily in `{top_holds['campaign_id']}` ({top_holds['gate_holds']} holds).\n\n"
                f"*Ask me about any specific campaign (e.g., `C01`, `C03`, `C04`) or say `create task` to assign a fix.*",
                None,
            )

        # 5. Best / Worst / Compare / Ranking
        if any(w in q for w in ["best", "top", "worst", "compare", "rank", "scale", "cut", "stop", "recommend"]):
            ranked = self.df.sort_values("cac_inr", ascending=True)
            best = ranked.iloc[0]
            worst = ranked.iloc[-1]
            context["last_campaign_id"] = best["campaign_id"]
            lines = ["### Live Campaign Efficiency Ranking (Lowest to Highest CAC)"]
            for _, r in ranked.iterrows():
                lines.append(
                    f"- **{r['campaign_id']} ({r['campaign_name']}):** ₹{r['cac_inr']:,.2f} CAC | "
                    f"{r['verified_visitors']:,} visitors | {r['show_up_rate_pct']}% show-up | Signal: **{r['signal']}**"
                )
            lines.append(
                f"\n**Actionable Takeaway:** Scale **{best['campaign_name']} (`{best['campaign_id']}`)** "
                f"(₹{best['cac_inr']:,.2f} CAC) and cut/trim **{worst['campaign_name']} (`{worst['campaign_id']}`)** "
                f"(₹{worst['cac_inr']:,.2f} CAC)."
            )
            return "\n".join(lines), None

        # 6. Targets vs Actuals / Budget / Summary / KPIs
        if any(w in q for w in ["target", "goal", "budget", "spend", "cac", "summary", "overview", "how are we doing", "actual"]):
            t = self.totals
            vis_gap = t["visitors"] - t["visitors_goal"]
            return (
                f"### Performance vs. Active Plan (`{self.snap['active_target']['target_version']}`)\n"
                f"* **Identified External People:** {t['identified']:,} / {t['identified_goal']:,}\n"
                f"* **External Registrants:** {t['registrants']:,} / {t['registration_goal']:,}\n"
                f"* **Verified External Visitors:** **{t['visitors']:,}** / {t['visitors_goal']:,} "
                f"({'+' if vis_gap >= 0 else ''}{vis_gap:,} vs goal)\n"
                f"* **Marketing Spend:** ₹{t['spend_inr']:,.0f} / ₹{t['budget_inr']:,.0f} "
                f"(Remaining reserve: **₹{t['budget_remaining_inr']:,.0f}**)\n"
                f"* **Blended CAC:** ₹{t['blended_cac']:,.2f} | **Overall Show-Up Rate:** {t['show_up_rate']}%\n"
                f"* **Data Hygiene:** Removed {self.snap['audit']['daily_dupes_removed']} daily, "
                f"{self.snap['audit']['reg_hist_dupes_removed']} history, and {self.snap['audit']['checkins_dupes_removed']} check-in duplicates; "
                f"excluded {self.snap['audit']['non_external_excluded']} internal/staff/test records.",
                None,
            )

        # 7. 2026 Strategy / Bets / Base vs Stretch
        if any(w in q for w in ["2026", "bet", "strategy", "stretch", "base case", "ice", "plan"]):
            lines = [
                "### 2026 Growth Strategy (Model Assumptions — Distinct from 2025 Actuals)",
                "* **Base Target:** **2,491** verified attendees (+21.5% YoY) on flat spend by shifting ₹96,000 from C02/C03 into student-led channels.",
                "* **Stretch Target:** **2,886** verified attendees (+40.8% YoY) by deploying the remaining reserve into BET-1 & BET-2.",
                "",
                "**Weighted ICE Prioritization (`[2×Impact + Confidence + Ease] / 4`):**",
            ]
            for b in STRATEGY_BETS:
                lines.append(
                    f"- **{b['id']} {b['name']}** (ICE {b['ice_score']}): +{b['base_visitors']} Base (₹{b['base_budget']:,}) → "
                    f"+{b['stretch_visitors']} Stretch (₹{b['stretch_budget']:,})"
                )
            return "\n".join(lines), None

        # 8. Tasks / Execution Status
        if any(w in q for w in ["task", "owner", "deadline", "execution", "todo"]):
            tasks = self.ws.get("tasks", [])
            if not tasks:
                return "There are currently no open tasks in the Execution Manager.", None
            lines = [f"### Current Execution Tasks ({len(tasks)} total)"]
            for t in tasks:
                lines.append(
                    f"- **`{t['id']}`** [{t['status']}] **{t['title']}** — Owner: {t['owner']} | Due: {t['deadline']} ({t['campaign_id']})"
                )
            return "\n".join(lines), None

        # Fallback: Honest guidance on what the analyst can compute
        return (
            "I can analyze live campaign data, diagnose bottlenecks, compare CAC/show-up rates, "
            "review 2026 strategy bets, or create execution tasks. Try asking:\n"
            "- *\"What are the biggest bottlenecks in our funnel?\"*\n"
            "- *\"Compare all campaigns by CAC and show-up rate\"*\n"
            "- *\"Diagnose C03\"* (followed by *\"Create a task for it\"*)\n"
            "- *\"How are we tracking against our targets and budget?\"*\n"
            "- *\"What is our 2025 sponsorship revenue?\"* (to test uncertainty handling)",
            None,
        )


# -----------------------------------------------------------------------------
# Main App Initialization
# -----------------------------------------------------------------------------
if "workspace" not in st.session_state:
    st.session_state.workspace = load_workspace_state()
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "assistant",
            "content": (
                "Ready. I am connected directly to the live deduplicated CampusFest dataset and Execution Manager. "
                "Ask me to diagnose funnel leaks, compare campaign CAC, check target gaps, or draft an action item."
            ),
        }
    ]
if "chat_context" not in st.session_state:
    st.session_state.chat_context = {}
if "pending_task" not in st.session_state:
    st.session_state.pending_task = None

# Sidebar Controls
with st.sidebar:
    st.markdown("## CampusFest Growth Center")
    st.caption("Challenge A: Attendee Growth Command Center")

    uploaded_file = st.file_uploader(
        "Upload Modified Dataset (.xlsx) to Test Live Updates",
        type=["xlsx"],
        help="Optional: replace the default dataset to verify dynamic recalculation.",
    )

    if uploaded_file is not None:
        data_source = uploaded_file
    elif os.path.exists(DEFAULT_DATA_PATH):
        data_source = DEFAULT_DATA_PATH
    elif os.path.exists(FALLBACK_DATA_PATH):
        data_source = FALLBACK_DATA_PATH
    else:
        st.error("`Attendee Dataset.xlsx` not found. Please upload it above or place it in `data/`.")
        st.stop()

    raw_tables = load_excel_tables(data_source)

    min_dt = raw_tables["daily"]["activity_date"].min().date()
    max_dt = date(2025, 4, 20)
    as_of_date = st.slider(
        "Snapshot Date (IST End-of-Day)",
        min_value=min_dt,
        max_value=max_dt,
        value=max_dt,
        format="YYYY-MM-DD",
        help="Strictly enforces point-in-time snapshots with zero future data leakage.",
    )

    st.divider()
    if st.button("Reset Spend & Status Overrides", use_container_width=True):
        st.session_state.workspace["spend_overrides"] = {}
        st.session_state.workspace["status_overrides"] = {}
        save_workspace_state(st.session_state.workspace)
        st.rerun()

# Compute live snapshot
snapshot = compute_snapshot(
    raw_tables,
    as_of_date,
    st.session_state.workspace.get("spend_overrides", {}),
    st.session_state.workspace.get("status_overrides", {}),
)
totals = snapshot["totals"]
camp_df = snapshot["camp_df"]

# Header
st.markdown(
    f"### CampusFest Growth Command Center &nbsp; "
    f"<span style='font-size:0.9rem;color:{PALETTE['muted']};font-weight:400;'>"
    f"Snapshot: {as_of_date} (Asia/Kolkata) | Active Plan: {snapshot['active_target']['target_version']}</span>",
    unsafe_allow_html=True,
)

# Top KPI Row
k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    st.markdown(
        f"<div class='metric-card'><div class='metric-label'>Verified Visitors</div>"
        f"<div class='metric-value'>{totals['visitors']:,}</div>"
        f"<div class='metric-sub'>Goal: {totals['visitors_goal']:,} ({totals['visitors']-totals['visitors_goal']:+,})</div></div>",
        unsafe_allow_html=True,
    )
with k2:
    st.markdown(
        f"<div class='metric-card'><div class='metric-label'>External Registrants</div>"
        f"<div class='metric-value'>{totals['registrants']:,}</div>"
        f"<div class='metric-sub'>Goal: {totals['registration_goal']:,} | Show-up: {totals['show_up_rate']}%</div></div>",
        unsafe_allow_html=True,
    )
with k3:
    st.markdown(
        f"<div class='metric-card'><div class='metric-label'>Marketing Spend</div>"
        f"<div class='metric-value'>₹{totals['spend_inr']:,.0f}</div>"
        f"<div class='metric-sub'>Reserve: ₹{totals['budget_remaining_inr']:,.0f} of ₹{totals['budget_inr']:,.0f}</div></div>",
        unsafe_allow_html=True,
    )
with k4:
    st.markdown(
        f"<div class='metric-card'><div class='metric-label'>Blended CAC</div>"
        f"<div class='metric-value'>₹{totals['blended_cac']:,.2f}</div>"
        f"<div class='metric-sub'>2026 Stretch Target: ₹103.95</div></div>",
        unsafe_allow_html=True,
    )
with k5:
    st.markdown(
        f"<div class='metric-card'><div class='metric-label'>Gate Holds</div>"
        f"<div class='metric-value' style='color:{PALETTE['red']};'>{totals['gate_holds']}</div>"
        f"<div class='metric-sub'>Denied or unverified external scans</div></div>",
        unsafe_allow_html=True,
    )

st.write("")

# Navigation Tabs
tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. Measure & Diagnose",
        "2. 2026 Strategy & Simulator",
        "3. Campaign & Task Execution",
        "4. Embedded Growth Analyst",
    ]
)

# -----------------------------------------------------------------------------
# TAB 1: Measure & Diagnose
# -----------------------------------------------------------------------------
with tab1:
    c_left, c_right = st.columns([1.15, 1])

    with c_left:
        st.markdown("#### End-to-End Attendee Funnel")
        funnel_fig = go.Figure(
            go.Funnel(
                y=["Identified External People", "External Registrants", "Verified External Visitors"],
                x=[totals["identified"], totals["registrants"], totals["visitors"]],
                textinfo="value+percent initial+percent previous",
                marker={"color": [PALETTE["indigo_soft"], PALETTE["amber_soft"], PALETTE["green_soft"]]},
            )
        )
        funnel_fig.update_layout(
            margin=dict(l=10, r=10, t=10, b=10),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=300,
        )
        st.plotly_chart(funnel_fig, use_container_width=True)

    with c_right:
        st.markdown("#### Registration Pacing vs. 2,800 Cap")
        if not snapshot["reg_daily"].empty:
            pace_fig = px.line(
                snapshot["reg_daily"],
                x="reg_date",
                y="cumulative_registrants",
                markers=False,
                color_discrete_sequence=[PALETTE["green"]],
            )
            pace_fig.add_hline(
                y=2800,
                line_dash="dash",
                line_color=PALETTE["red"],
                annotation_text="2025 Cap (2,800)",
            )
            pace_fig.add_hline(
                y=totals["registration_goal"],
                line_dash="dot",
                line_color=PALETTE["indigo"],
                annotation_text=f"Goal ({totals['registration_goal']:,})",
            )
            pace_fig.update_layout(
                margin=dict(l=10, r=10, t=10, b=10),
                xaxis_title="Date",
                yaxis_title="Cumulative Registrants",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                height=300,
            )
            st.plotly_chart(pace_fig, use_container_width=True)

    st.markdown("#### Channel Diagnostics: CAC vs. Show-Up Rate")
    scatter_fig = px.scatter(
        camp_df,
        x="cac_inr",
        y="show_up_rate_pct",
        size="verified_visitors",
        color="signal",
        hover_name="campaign_name",
        text="campaign_id",
        color_discrete_map={
            "Scale": PALETTE["green"],
            "Optimize": PALETTE["amber"],
            "Stop / Cut": PALETTE["red"],
        },
        labels={"cac_inr": "CAC (₹ / Verified Visitor)", "show_up_rate_pct": "Show-Up Rate (%)"},
    )
    scatter_fig.update_traces(textposition="top center")
    scatter_fig.update_layout(
        margin=dict(l=10, r=10, t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=340,
    )
    st.plotly_chart(scatter_fig, use_container_width=True)

    st.markdown("#### Campaign Performance Breakdown")
    display_cols = [
        "campaign_id",
        "campaign_name",
        "owner_name",
        "identified_people",
        "registrants",
        "verified_visitors",
        "show_up_rate_pct",
        "spend_inr",
        "cac_inr",
        "gate_holds",
        "opt_out_rate_pct",
        "signal",
    ]
    st.dataframe(camp_df[display_cols], use_container_width=True, hide_index=True)

    with st.expander("Data Hygiene & Deduplication Audit"):
        a = snapshot["audit"]
        st.write(
            f"- Removed **{a['daily_dupes_removed']}** duplicate `Daily Marketing` rows, "
            f"**{a['reg_hist_dupes_removed']}** duplicate `Registration History` rows, and "
            f"**{a['checkins_dupes_removed']}** duplicate `Check-ins` rows by stable ID.\n"
            f"- Excluded **{a['non_external_excluded']}** non-external people (`internal`, `staff`, `test`) from attendee counts."
        )

# -----------------------------------------------------------------------------
# TAB 2: 2026 Strategy & Interactive Budget Simulator
# -----------------------------------------------------------------------------
with tab2:
    st.markdown("#### Weighted ICE Prioritization & Capital Allocation Simulator")
    st.caption(
        "Model Assumptions (2026 Plan): Reallocate ₹96,000 from high-CAC paid media (C03 cut 100%, C02 trimmed 40%) "
        "plus ₹25,540 reserve into top student-led loops."
    )

    bets_df = pd.DataFrame(STRATEGY_BETS)
    st.dataframe(
        bets_df[
            [
                "id",
                "name",
                "ice_score",
                "base_budget",
                "base_visitors",
                "stretch_budget",
                "stretch_visitors",
                "scale_rule",
                "stop_rule",
            ]
        ],
        use_container_width=True,
        hide_index=True,
    )

    st.markdown("#### Live What-If Budget Reallocation")
    s1, s2, s3 = st.columns(3)
    with s1:
        b1_budget = st.slider("BET-1 Contingent Bundles (₹)", 20000, 65000, 50000, step=2500)
        b2_budget = st.slider("BET-2 Tiered Squad Referrals (₹)", 15000, 50000, 35540, step=1000)
    with s2:
        b4_budget = st.slider("BET-4 Search & Niche Clubs (₹)", 10000, 30000, 18000, step=1000)
        b3_budget = st.slider("BET-3 Pre-Verified Passes (₹)", 4000, 15000, 8000, step=1000)
    with s3:
        b5_budget = st.slider("BET-5 24h WhatsApp/SMS Nudges (₹)", 5000, 20000, 10000, step=1000)

    # Incremental yield based on deck marginal CACs
    inc_visitors = (
        int(b1_budget / 105.5)
        + int(b2_budget / 90.2)
        + int(b4_budget / 116.9)
        + int(b3_budget / 156.8)
        + int(b5_budget / 137.0)
    )
    retained_base = 2050 - 175 - 135  # 2025 actuals minus C03 (100%) and C02 (40%) cuts
    projected_total = retained_base + inc_visitors
    total_sim_spend = (274000 - 96000) + b1_budget + b2_budget + b4_budget + b3_budget + b5_budget
    proj_cac = total_sim_spend / projected_total if projected_total > 0 else 0

    m1, m2, m3 = st.columns(3)
    m1.metric("Projected 2026 Verified Visitors", f"{projected_total:,}", f"{projected_total - 2050:+,} vs 2025")
    m2.metric("Total Simulated Spend", f"₹{total_sim_spend:,.0f}", f"₹{300000 - total_sim_spend:,.0f} vs ₹3L cap")
    m3.metric("Projected Blended CAC", f"₹{proj_cac:,.2f}", f"{proj_cac - totals['blended_cac']:+.2f} vs 2025")

# -----------------------------------------------------------------------------
# TAB 3: Campaign & Task Execution Manager (Persistent CRUD)
# -----------------------------------------------------------------------------
with tab3:
    col_edit, col_tasks = st.columns([1, 1.35])

    with col_edit:
        st.markdown("#### Live Campaign Controls")
        st.caption("Edits persist to `workspace_state.json` and immediately update all charts and chatbot calculations.")
        selected_cid = st.selectbox(
            "Select Campaign to Update",
            options=camp_df["campaign_id"].tolist(),
            format_func=lambda x: f"{x} — {camp_df.loc[camp_df['campaign_id']==x, 'campaign_name'].values[0]}",
        )
        curr_row = camp_df[camp_df["campaign_id"] == selected_cid].iloc[0]

        new_spend = st.number_input(
            "Adjusted Marketing Spend (₹)",
            min_value=0.0,
            value=float(curr_row["spend_inr"]),
            step=1000.0,
        )
        new_signal = st.selectbox(
            "Decision Status Override",
            options=["Scale", "Optimize", "Stop / Cut"],
            index=["Scale", "Optimize", "Stop / Cut"].index(curr_row["signal"]),
        )
        if st.button("Save Campaign Update", type="primary", use_container_width=True):
            st.session_state.workspace["spend_overrides"][selected_cid] = new_spend
            st.session_state.workspace["status_overrides"][selected_cid] = new_signal
            save_workspace_state(st.session_state.workspace)
            st.success(f"Updated {selected_cid}. Dashboard and Growth Analyst refreshed.")
            st.rerun()

    with col_tasks:
        st.markdown("#### Action Items & Task Tracker")
        tasks = st.session_state.workspace.get("tasks", [])
        if tasks:
            t_df = pd.DataFrame(tasks)
            edited_tasks = st.data_editor(
                t_df,
                use_container_width=True,
                hide_index=True,
                column_config={
                    "status": st.column_config.SelectboxColumn(
                        "Status", options=["Open", "In Progress", "Blocked", "Done"]
                    ),
                    "priority": st.column_config.SelectboxColumn(
                        "Priority", options=["High", "Medium", "Low"]
                    ),
                },
            )
            if st.button("Save Task Table Changes"):
                st.session_state.workspace["tasks"] = edited_tasks.to_dict(orient="records")
                save_workspace_state(st.session_state.workspace)
                st.success("Task updates saved.")
                st.rerun()

        with st.expander("Add New Task"):
            with st.form("add_task_form", clear_on_submit=True):
                t_title = st.text_input("Task Title")
                c_a, c_b = st.columns(2)
                t_camp = c_a.selectbox("Campaign", ["ALL"] + camp_df["campaign_id"].tolist())
                t_owner = c_b.selectbox("Owner", ["Meera Iyer", "Arjun Verma", "Nisha Rao", "Dev Malhotra"])
                c_c, c_d = st.columns(2)
                t_due = c_c.date_input("Deadline", value=date(2026, 3, 15))
                t_prio = c_d.selectbox("Priority", ["High", "Medium", "Low"])
                t_notes = st.text_input("Notes")
                if st.form_submit_button("Add Task") and t_title.strip():
                    next_id = f"TSK-{len(st.session_state.workspace['tasks']) + 1:02d}"
                    st.session_state.workspace["tasks"].append(
                        {
                            "id": next_id,
                            "title": t_title.strip(),
                            "campaign_id": t_camp,
                            "owner": t_owner,
                            "deadline": str(t_due),
                            "priority": t_prio,
                            "status": "Open",
                            "notes": t_notes.strip(),
                        }
                    )
                    save_workspace_state(st.session_state.workspace)
                    st.rerun()

# -----------------------------------------------------------------------------
# TAB 4: Embedded Growth Analyst Copilot (Zero API Key)
# -----------------------------------------------------------------------------
with tab4:
    st.markdown("#### Embedded Growth Analyst & Copilot")
    st.caption(
        "Runs 100% locally with zero API keys. Queries live deduplicated data, remembers follow-up context, "
        "drafts confirmable tasks, and flags unsupported questions honestly."
    )

    # Quick-prompt buttons
    q_cols = st.columns(4)
    quick_prompts = [
        "What are the biggest bottlenecks?",
        "Compare all campaigns by CAC",
        "Diagnose C03",
        "What is our sponsorship revenue?",
    ]
    triggered_prompt = None
    for idx, qp in enumerate(quick_prompts):
        if q_cols[idx].button(qp, use_container_width=True):
            triggered_prompt = qp

    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Pending task confirmation workflow
    if st.session_state.pending_task is not None:
        pt = st.session_state.pending_task
        with st.container(border=True):
            st.markdown(f"**Proposed Task:** {pt['title']} (`{pt['campaign_id']}` — Owner: {pt['owner']})")
            b_ok, b_cancel = st.columns([1, 1])
            if b_ok.button("Confirm & Add Task", type="primary"):
                next_id = f"TSK-{len(st.session_state.workspace['tasks']) + 1:02d}"
                pt["id"] = next_id
                st.session_state.workspace["tasks"].append(pt)
                save_workspace_state(st.session_state.workspace)
                st.session_state.pending_task = None
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": f"Added task **`{next_id}`**: *{pt['title']}* to the Execution Manager."}
                )
                st.rerun()
            if b_cancel.button("Dismiss"):
                st.session_state.pending_task = None
                st.rerun()

    user_input = st.chat_input("Ask about campaigns, CAC, bottlenecks, 2026 bets, or type 'create task'...")
    active_query = triggered_prompt or user_input

    if active_query:
        st.session_state.chat_history.append({"role": "user", "content": active_query})
        analyst = LocalGrowthAnalyst(snapshot, st.session_state.workspace)
        reply, proposed = analyst.answer(active_query, st.session_state.chat_context)
        st.session_state.chat_history.append({"role": "assistant", "content": reply})
        if proposed is not None:
            st.session_state.pending_task = proposed
        st.rerun()
