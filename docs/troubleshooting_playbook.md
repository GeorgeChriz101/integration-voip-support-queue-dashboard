# Integration, VoIP, and SMS Troubleshooting Playbook

## Accounting Integration Issues

Check:

1. Integration authentication status
2. Accounting token expiration
3. Invoice/customer identifiers
4. Field mappings
5. Duplicate synchronization attempts
6. Tax configuration
7. API response or error code

Common patterns include:

- SYNC-400
- SYNC-401
- SYNC-409

Escalate when correct data repeatedly fails synchronization.

---

## VoIP Issues

Check:

1. User/device registration
2. SIP registration state
3. Network connectivity
4. Firewall restrictions
5. Call direction
6. Carrier/provider status
7. Error response

Common patterns include:

- VOIP-408
- VOIP-503

For call-quality issues, collect:

- Time of call
- Origin number
- Destination number
- Direction
- Approximate duration
- Network conditions

---

## SMS Issues

Check:

1. Destination number format
2. Sender configuration
3. Messaging provider response
4. Carrier rejection
5. Rate limits
6. Blocked sender conditions

Common patterns include:

- SMS-400
- SMS-429

Multiple SMS-429 events may indicate provider throttling or rate limiting.

---

## Authentication Issues

Check:

1. Token validity
2. Credential expiration
3. User permissions
4. API permissions
5. Account configuration

Common patterns include:

- AUTH-401
- AUTH-403

---

## Escalation Principle

Support should first create reproducible evidence.

Engineering should receive:

- What happened
- What should have happened
- How to reproduce it
- What support already checked
- Relevant error codes
- Customer impact
