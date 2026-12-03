# Power BI Dashboard Guide

## Recommended Dataset

Import:

data/processed/tickets_analyzed.csv

Additional supporting datasets:

- category_summary.csv
- support_group_summary.csv
- recurring_issue_patterns.csv
- engineering_handoff_queue.csv
- backlog_queue.csv
- sla_risk_queue.csv

## Recommended Dashboard Page

Title:

Integration and VoIP Support Queue Dashboard

## KPI Cards

Create cards for:

- Total Tickets
- Open Backlog
- SLA Breaches
- SLA At Risk
- Critical Tickets
- Engineering Escalations
- Average Resolution Time

## Visual 1 — Tickets by Category

Chart:
Clustered column chart

Axis:
category

Value:
Count of ticket_id

## Visual 2 — Ticket Status

Chart:
Donut chart

Legend:
status

Value:
Count of ticket_id

## Visual 3 — SLA Status

Chart:
Column or donut chart

Legend:
sla_status

Value:
Count of ticket_id

## Visual 4 — Support Group Workload

Use:

support_group_summary.csv

Fields:

- assigned_group
- total_tickets
- open_tickets
- breached_tickets
- escalations

## Visual 5 — Recurring Error Patterns

Use:

recurring_issue_patterns.csv

Display:

- issue_type
- error_code
- root_cause
- ticket_count

Sort by ticket_count descending.

## Visual 6 — High-Risk Ticket Table

Use:

sla_risk_queue.csv

Columns:

- ticket_id
- customer_id
- category
- priority
- status
- assigned_group
- ticket_age_hours
- sla_status
- triage_band

## Recommended Slicers

Add slicers for:

- category
- priority
- status
- assigned_group
- sla_status
- triage_band

These filters allow support leads to quickly isolate high-priority or at-risk incidents.
