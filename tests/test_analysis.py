from pathlib import Path
import pandas as pd

BASE = Path("data/processed")


def test_analyzed_file_exists():
    assert (BASE / "tickets_analyzed.csv").exists()


def test_ticket_count():
    df = pd.read_csv(BASE / "tickets_analyzed.csv")
    assert len(df) == 150


def test_required_analysis_columns():
    df = pd.read_csv(BASE / "tickets_analyzed.csv")

    expected = {
        "ticket_age_hours",
        "ticket_age_days",
        "sla_status",
        "triage_score",
        "triage_band",
        "engineering_escalation"
    }

    assert expected.issubset(set(df.columns))


def test_sla_values_are_valid():
    df = pd.read_csv(BASE / "tickets_analyzed.csv")

    allowed = {
        "Met",
        "Within SLA",
        "At Risk",
        "Breached"
    }

    assert set(df["sla_status"]).issubset(allowed)


def test_triage_values_are_valid():
    df = pd.read_csv(BASE / "tickets_analyzed.csv")

    allowed = {
        "Critical",
        "High",
        "Medium",
        "Low"
    }

    assert set(df["triage_band"]).issubset(allowed)


def test_backlog_contains_only_unresolved():
    df = pd.read_csv(BASE / "backlog_queue.csv")
    assert (df["status"] != "Resolved").all()


def test_engineering_handoff_exists():
    df = pd.read_csv(
        BASE / "engineering_handoff_queue.csv"
    )

    assert len(df) > 0
    assert "requested_engineering_action" in df.columns
    assert "reproduction_summary" in df.columns


def test_recurring_patterns_exist():
    df = pd.read_csv(
        BASE / "recurring_issue_patterns.csv"
    )

    assert len(df) > 0
    assert "ticket_count" in df.columns
