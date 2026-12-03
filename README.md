# Integration and VoIP Support Queue Dashboard

A technical-support analytics project that simulates software integration, VoIP, SMS, and authentication incidents and analyzes queue health, SLA risk, ticket aging, recurring error patterns, and engineering escalations.

## Business Scenario

A technical solutions team supports customers using software integrations and communication services.

The support queue includes incidents involving:

- Accounting integrations
- VoIP calling
- SMS messaging
- Authentication
- API and provider errors

Support leaders need visibility into which tickets require immediate attention, which incidents are approaching SLA limits, and which repeated errors may indicate larger technical problems.

## Project Scope

The project analyzes 150 synthetic support tickets.

The workflow includes:

- Backlog aging
- Resolution-time analysis
- SLA risk detection
- Priority-based triage
- Recurring error analysis
- Support-group workload analysis
- Engineering escalation identification
- Power BI-ready datasets
- Excel dashboard
- Troubleshooting documentation

## Support Categories

### Accounting Integration

Examples:

- Invoice sync failures
- Payment sync failures
- Duplicate accounting records
- Tax mapping errors
- Customer mapping errors

### VoIP

Examples:

- Outbound call failures
- Inbound call failures
- Call quality issues
- Phone registration failures
- Dropped calls

### SMS

Examples:

- SMS delivery failures
- Delayed messages
- Provider rejection
- Invalid phone numbers

### Authentication

Examples:

- Login failures
- Expired tokens
- Permission errors
- API authentication failures

## SLA Targets

- P1: 4 hours
- P2: 8 hours
- P3: 24 hours
- P4: 48 hours

Each ticket is classified as:

- Met
- Within SLA
- At Risk
- Breached

## Triage Model

The project calculates an urgency score using:

- Priority
- Current ticket status
- SLA position

The final triage bands are:

- Critical
- High
- Medium
- Low

## Processed Outputs

The analysis creates:

- tickets_analyzed.csv
- backlog_queue.csv
- sla_risk_queue.csv
- recurring_issue_patterns.csv
- support_group_summary.csv
- category_summary.csv
- engineering_handoff_queue.csv

## Excel Dashboard

The generated workbook is:

reports/integration_voip_support_queue_dashboard.xlsx

It includes:

- Executive Summary
- Status Summary
- Priority Summary
- SLA Summary
- Triage Summary
- Backlog Queue
- SLA Risk Queue
- Recurring Issues
- Support Group Summary
- Category Summary
- Engineering Handoff
- All Tickets

The executive summary also includes ticket-status and category charts.

## Power BI

The processed CSV files are designed for use in Power BI.

Recommended dashboard metrics include:

- Total Tickets
- Open Backlog
- SLA Breaches
- SLA At Risk
- Critical Tickets
- Engineering Escalations
- Average Resolution Time

Recommended filters include:

- Category
- Priority
- Status
- Support Group
- SLA Status
- Triage Band

See:

docs/power_bi_dashboard_guide.md

## Engineering Handoff

High-risk tickets are converted into structured engineering handoff records containing:

- Ticket and customer identifiers
- Issue category
- Error code
- Priority
- Customer impact
- Suspected root cause
- SLA condition
- Reproduction summary
- Requested engineering action

## Troubleshooting Documentation

The project includes troubleshooting guidance for:

- Accounting integration failures
- VoIP incidents
- SMS failures
- Authentication issues

The workflow emphasizes collecting reproducible evidence before escalation.

## Repository Structure

data/raw
Synthetic support ticket data.

data/processed
Analyzed tickets and dashboard-ready datasets.

docs
Triage, troubleshooting, methodology, engineering handoff, and Power BI documentation.

reports
Generated Excel dashboard.

scripts
Python generation, analysis, and reporting scripts.

tests
Automated validation tests.

## Run the Project

Activate the environment:

    source .venv/bin/activate

Generate tickets:

    python scripts/generate_tickets.py

Analyze tickets:

    python scripts/analyze_tickets.py

Build dashboard:

    python scripts/build_excel_report.py

Run tests:

    pytest -v

## Key Learning

A support queue should not be managed only by ticket age or priority.

Effective triage requires combining customer impact, SLA position, priority, recurring error patterns, and technical context.

The project also demonstrates the importance of structured engineering handoffs. A useful escalation should include enough evidence for engineering to begin investigation without repeating the support team's initial troubleshooting.

## Technologies

- Python
- pandas
- Excel
- Power BI-ready datasets
- openpyxl
- pytest
- Git

## Portfolio Context

This project was created as a technical-solutions portfolio exercise focused on support operations, issue triage, SLA management, dashboard reporting, technical troubleshooting, and engineering escalation.
