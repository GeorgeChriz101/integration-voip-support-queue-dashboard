# Data Dictionary

## Core Ticket Fields

| Field | Description |
|---|---|
| ticket_id | Unique support ticket identifier |
| customer_id | Simulated customer identifier |
| category | Major support category |
| issue_type | Specific reported issue |
| priority | P1 through P4 urgency |
| status | Current ticket state |
| assigned_group | Support team currently responsible |
| created_at | Ticket creation timestamp |
| resolved_at | Resolution timestamp if closed |
| resolution_hours | Original simulated resolution duration |
| sla_target_hours | Maximum target resolution time |
| error_code | Simulated application/provider error |
| root_cause | Simulated likely cause |
| customer_impact | Description of business impact |

## Calculated Fields

| Field | Description |
|---|---|
| ticket_age_hours | Total age of ticket |
| ticket_age_days | Ticket age converted to days |
| sla_status | Met, Within SLA, At Risk, or Breached |
| triage_score | Numerical urgency score |
| triage_band | Critical, High, Medium, or Low |
| engineering_escalation | Whether ticket should be considered for engineering handoff |
