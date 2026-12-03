# Engineering Handoff Guide

## Purpose

Engineering handoffs should contain enough information for an engineer to begin investigating without repeatedly requesting basic ticket details.

## Required Information

Include:

- Ticket ID
- Customer ID
- Issue category
- Issue type
- Priority
- Customer impact
- Error code
- Current support group
- Ticket age
- SLA status
- Suspected root cause

## Reproduction Information

Document:

1. What workflow the customer attempted
2. What was expected to happen
3. What actually happened
4. Exact error message or error code
5. Whether the issue can be reproduced
6. Configuration or account details already checked
7. Troubleshooting already performed

## Evidence

Where available, include:

- Application logs
- Provider responses
- Screenshots
- Request timestamps
- Request or correlation IDs
- Configuration details
- Examples of successful and failed records

## Engineering Request

State clearly what support needs engineering to determine.

Examples:

- Confirm whether a code defect exists
- Verify provider/API behavior
- Review infrastructure or networking
- Identify incorrect configuration
- Determine if a deployment introduced the issue

## Avoid

Do not escalate tickets with only:

"Customer says it does not work."

The handoff should allow engineering to reproduce or begin investigating the issue immediately.
