# Project Methodology

## Objective

This project simulates a technical support operation handling software integration, VoIP, SMS, and authentication incidents.

The purpose is to analyze queue health, identify SLA risk, detect recurring error patterns, prioritize tickets, and create consistent engineering escalation records.

## Dataset

The project uses 150 synthetic support tickets covering:

- Accounting integrations
- VoIP
- SMS
- Authentication

Each ticket contains fields such as:

- Ticket ID
- Customer ID
- Issue category
- Issue type
- Priority
- Status
- Assigned support group
- Created timestamp
- Resolved timestamp
- SLA target
- Error code
- Root cause
- Customer impact

## Analysis Workflow

1. Generate synthetic support tickets.
2. Calculate ticket age and resolution time.
3. Compare ticket age against SLA targets.
4. Assign SLA status.
5. Calculate a triage score.
6. Classify tickets into triage bands.
7. Identify engineering escalation candidates.
8. Aggregate recurring issue patterns.
9. Analyze support group workload.
10. Produce Power BI-ready datasets and an Excel dashboard.

## SLA Logic

Priority targets:

- P1: 4 hours
- P2: 8 hours
- P3: 24 hours
- P4: 48 hours

SLA classifications:

- Met
- Within SLA
- At Risk
- Breached

## Triage Model

Triage scoring combines:

- Ticket priority
- Ticket status
- SLA status

Higher scores indicate greater operational urgency.

Triage bands:

- Critical
- High
- Medium
- Low

## Engineering Escalation

A ticket can be selected for engineering escalation when:

- It is already marked Escalated
- It reaches Critical triage level
- It is P1 or P2 and has breached SLA

## Tools

- Python
- pandas
- Excel
- Power BI-ready CSV datasets
- openpyxl
- pytest
- Git
