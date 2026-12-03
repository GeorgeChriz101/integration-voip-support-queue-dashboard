import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw/support_tickets_raw.csv")
OUTPUT_DIR = Path("data/processed")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RAW_PATH)

df["created_at"] = pd.to_datetime(df["created_at"])
df["resolved_at"] = pd.to_datetime(
    df["resolved_at"],
    errors="coerce"
)

# Use a fixed analysis date so the project is reproducible
analysis_date = pd.Timestamp("2026-09-01 12:00:00")

# --------------------------------------------------------
# Ticket age
# --------------------------------------------------------

df["ticket_age_hours"] = (
    (
        df["resolved_at"].fillna(analysis_date)
        - df["created_at"]
    ).dt.total_seconds() / 3600
).round(1)

df["ticket_age_days"] = (
    df["ticket_age_hours"] / 24
).round(1)

# --------------------------------------------------------
# SLA Status
# --------------------------------------------------------

def calculate_sla_status(row):
    age = row["ticket_age_hours"]
    target = row["sla_target_hours"]

    if row["status"] == "Resolved":
        if age > target:
            return "Breached"
        return "Met"

    ratio = age / target

    if ratio >= 1:
        return "Breached"
    elif ratio >= 0.75:
        return "At Risk"
    else:
        return "Within SLA"


df["sla_status"] = df.apply(
    calculate_sla_status,
    axis=1
)

# --------------------------------------------------------
# Triage score
# --------------------------------------------------------

priority_score = {
    "P1": 4,
    "P2": 3,
    "P3": 2,
    "P4": 1
}

status_score = {
    "Escalated": 4,
    "Open": 3,
    "In Progress": 2,
    "Waiting on Customer": 1,
    "Resolved": 0
}

sla_score = {
    "Breached": 4,
    "At Risk": 3,
    "Within SLA": 1,
    "Met": 0
}

df["triage_score"] = (
    df["priority"].map(priority_score)
    + df["status"].map(status_score)
    + df["sla_status"].map(sla_score)
)

# --------------------------------------------------------
# Triage band
# --------------------------------------------------------

def triage_band(score):
    if score >= 10:
        return "Critical"
    elif score >= 7:
        return "High"
    elif score >= 4:
        return "Medium"
    return "Low"


df["triage_band"] = df["triage_score"].apply(
    triage_band
)

# --------------------------------------------------------
# Escalation candidate
# --------------------------------------------------------

df["engineering_escalation"] = (
    (df["status"] == "Escalated")
    | (df["triage_band"] == "Critical")
    | (
        (df["sla_status"] == "Breached")
        & (df["priority"].isin(["P1", "P2"]))
    )
)

# --------------------------------------------------------
# Main processed dataset
# --------------------------------------------------------

df.to_csv(
    OUTPUT_DIR / "tickets_analyzed.csv",
    index=False
)

# --------------------------------------------------------
# Backlog
# --------------------------------------------------------

backlog = df[
    df["status"] != "Resolved"
].copy()

backlog = backlog.sort_values(
    ["triage_score", "ticket_age_hours"],
    ascending=[False, False]
)

backlog.to_csv(
    OUTPUT_DIR / "backlog_queue.csv",
    index=False
)

# --------------------------------------------------------
# SLA Risk
# --------------------------------------------------------

sla_risk = df[
    df["sla_status"].isin(
        ["Breached", "At Risk"]
    )
].copy()

sla_risk = sla_risk.sort_values(
    ["triage_score", "ticket_age_hours"],
    ascending=[False, False]
)

sla_risk.to_csv(
    OUTPUT_DIR / "sla_risk_queue.csv",
    index=False
)

# --------------------------------------------------------
# Issue Pattern Summary
# --------------------------------------------------------

issue_patterns = (
    df.groupby([
        "category",
        "issue_type",
        "error_code",
        "root_cause"
    ])
    .agg(
        ticket_count=("ticket_id", "count"),
        avg_age_hours=("ticket_age_hours", "mean")
    )
    .reset_index()
)

issue_patterns["avg_age_hours"] = (
    issue_patterns["avg_age_hours"].round(1)
)

issue_patterns = issue_patterns.sort_values(
    "ticket_count",
    ascending=False
)

issue_patterns.to_csv(
    OUTPUT_DIR / "recurring_issue_patterns.csv",
    index=False
)

# --------------------------------------------------------
# Support Group Summary
# --------------------------------------------------------

group_summary = (
    df.groupby("assigned_group")
    .agg(
        total_tickets=("ticket_id", "count"),
        open_tickets=(
            "status",
            lambda x: (x != "Resolved").sum()
        ),
        breached_tickets=(
            "sla_status",
            lambda x: (x == "Breached").sum()
        ),
        escalations=(
            "engineering_escalation",
            "sum"
        ),
        avg_ticket_age_hours=(
            "ticket_age_hours",
            "mean"
        )
    )
    .reset_index()
)

group_summary["avg_ticket_age_hours"] = (
    group_summary["avg_ticket_age_hours"].round(1)
)

group_summary.to_csv(
    OUTPUT_DIR / "support_group_summary.csv",
    index=False
)

# --------------------------------------------------------
# Category Summary
# --------------------------------------------------------

category_summary = (
    df.groupby("category")
    .agg(
        total_tickets=("ticket_id", "count"),
        unresolved=(
            "status",
            lambda x: (x != "Resolved").sum()
        ),
        sla_breaches=(
            "sla_status",
            lambda x: (x == "Breached").sum()
        ),
        avg_ticket_age_hours=(
            "ticket_age_hours",
            "mean"
        )
    )
    .reset_index()
)

category_summary["avg_ticket_age_hours"] = (
    category_summary["avg_ticket_age_hours"].round(1)
)

category_summary.to_csv(
    OUTPUT_DIR / "category_summary.csv",
    index=False
)

# --------------------------------------------------------
# Engineering handoff dataset
# --------------------------------------------------------

handoff = df[
    df["engineering_escalation"]
].copy()

handoff = handoff[[
    "ticket_id",
    "customer_id",
    "category",
    "issue_type",
    "priority",
    "status",
    "assigned_group",
    "error_code",
    "root_cause",
    "customer_impact",
    "ticket_age_hours",
    "sla_status",
    "triage_band"
]]

handoff["reproduction_summary"] = (
    "Review reported workflow, reproduce using ticket context, "
    "verify configuration, logs, and provider response."
)

handoff["requested_engineering_action"] = (
    "Confirm root cause and determine whether code, configuration, "
    "provider, or infrastructure remediation is required."
)

handoff.to_csv(
    OUTPUT_DIR / "engineering_handoff_queue.csv",
    index=False
)

print("Ticket analysis complete.")
print()
print(f"Total tickets: {len(df)}")
print(f"Backlog tickets: {len(backlog)}")
print(f"SLA risk/breach tickets: {len(sla_risk)}")
print(f"Engineering escalations: {len(handoff)}")
print()
print("SLA status:")
print(df["sla_status"].value_counts())
print()
print("Triage bands:")
print(df["triage_band"].value_counts())
