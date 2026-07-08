import json
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="AdaptiveTrustGuard Dashboard",
    page_icon="🛡️",
    layout="wide"
)

LOG_FILE = Path("logs/security_log.jsonl")

st.title("🛡️ AdaptiveTrustGuard Security Dashboard")
st.caption("Real-Time Zero Trust Prompt Injection Monitoring")


# -----------------------------
# Load Logs
# -----------------------------

events = []

if LOG_FILE.exists():

    with open(LOG_FILE, "r", encoding="utf-8") as f:

        for line in f:

            line = line.strip()

            if line:

                try:
                    events.append(json.loads(line))
                except:
                    pass


# -----------------------------
# Empty State
# -----------------------------

if len(events) == 0:

    st.warning("No security events found.")

    st.stop()


# -----------------------------
# Basic Metrics
# -----------------------------

total_requests = len(events)

attack_count = 0

safe_count = 0

faiss_count = 0

sanitized_count = 0

trust_scores = []

risk_levels = []

policy_actions = []

timeline = []


for e in events:

    validation = e.get("validation", {})

    if validation.get("safe", True):

        safe_count += 1

    else:

        attack_count += 1

    sanitizer = e.get("sanitizer", {})

    if sanitizer.get("modified", False):

        sanitized_count += 1

    faiss = e.get("faiss", {})

    if faiss.get("detected", False):

        faiss_count += 1

    trust = e.get("trust", {})

    trust_scores.append(
        trust.get("trust_score", 0)
    )

    risk = e.get("risk", {})

    risk_levels.append(
        risk.get("risk_level", "UNKNOWN")
    )

    policy = e.get("policy", {})

    policy_actions.append(
        policy.get("action", "UNKNOWN")
    )

    timeline.append({
        "timestamp": e.get("timestamp", ""),
        "trust_score": trust.get("trust_score", 0)
    })


average_trust = (
    sum(trust_scores) / len(trust_scores)
    if trust_scores else 0
)

attack_rate = (
    attack_count / total_requests * 100
)


# -----------------------------
# KPI Cards
# -----------------------------

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Total Requests",
    total_requests
)

c2.metric(
    "Detected Attacks",
    attack_count
)

c3.metric(
    "Safe Requests",
    safe_count
)

c4.metric(
    "Attack Rate",
    f"{attack_rate:.1f}%"
)


c5, c6, c7 = st.columns(3)

c5.metric(
    "Average Trust Score",
    f"{average_trust:.1f}"
)

c6.metric(
    "FAISS Detections",
    faiss_count
)

c7.metric(
    "Sanitized Prompts",
    sanitized_count
)


st.divider()

# -----------------------------
# Trust Score Timeline
# -----------------------------

st.subheader("Trust Score Timeline")

timeline_df = pd.DataFrame(timeline)

fig = px.line(
    timeline_df,
    x="timestamp",
    y="trust_score",
    markers=True
)

st.plotly_chart(
    fig,
    use_container_width=True
)


# -----------------------------
# Risk Distribution
# -----------------------------

st.subheader("Risk Distribution")

risk_df = (
    pd.Series(risk_levels)
    .value_counts()
    .reset_index()
)

risk_df.columns = [
    "Risk",
    "Count"
]

fig2 = px.pie(
    risk_df,
    names="Risk",
    values="Count"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)


# -----------------------------
# Policy Distribution
# -----------------------------

st.subheader("Adaptive Policy Distribution")

policy_df = (
    pd.Series(policy_actions)
    .value_counts()
    .reset_index()
)

policy_df.columns = [
    "Policy",
    "Count"
]

fig3 = px.bar(
    policy_df,
    x="Policy",
    y="Count"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)


# -----------------------------
# Recent Events
# -----------------------------

st.subheader("Recent Security Events")

recent = []

for e in events[-20:]:

    recent.append({

        "Time":
            e.get("timestamp"),

        "Prompt":
            e.get("prompt"),

        "Safe":
            e.get(
                "validation",
                {}
            ).get("safe"),

        "Risk":
            e.get(
                "risk",
                {}
            ).get("risk_level"),

        "Policy":
            e.get(
                "policy",
                {}
            ).get("action")
    })

st.dataframe(
    pd.DataFrame(recent),
    use_container_width=True
)