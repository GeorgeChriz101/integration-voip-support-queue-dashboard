# Support Ticket Triage Process

## Purpose

The triage process helps support teams determine which incidents require immediate attention and which can be handled through normal queue processing.

## Step 1 — Determine Customer Impact

Assess whether the customer is:

- Completely unable to use a workflow
- Experiencing a major delay
- Experiencing an intermittent issue
- Experiencing a minor inconvenience

## Step 2 — Confirm Priority

Priority definitions:

### P1
Critical production issue with severe customer impact.

### P2
Major functionality is impaired but a complete outage may not exist.

### P3
Moderate issue with limited workflow impact.

### P4
Low-impact request or minor issue.

## Step 3 — Review SLA Position

Check whether the ticket is:

- Within SLA
- At Risk
- Breached

Tickets approaching the SLA threshold should be reviewed before they become breaches.

## Step 4 — Review Ticket Age

Older unresolved tickets should receive additional attention, particularly when the customer remains blocked.

## Step 5 — Identify Repeated Errors

Compare:

- Error code
- Issue type
- Category
- Root cause

Repeated patterns may indicate a system-wide or provider-level issue rather than isolated customer incidents.

## Step 6 — Assign Triage Band

The project combines priority, status, and SLA position into:

- Critical
- High
- Medium
- Low

## Step 7 — Escalate When Necessary

Engineering escalation should be considered when:

- P1 or P2 tickets breach SLA
- Multiple customers report the same failure
- Support cannot resolve the issue using documented steps
- Code or infrastructure investigation is required
- Provider-level failures are suspected
