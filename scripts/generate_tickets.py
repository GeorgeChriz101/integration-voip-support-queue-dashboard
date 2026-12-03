import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

NUM_TICKETS = 150
START_DATE = datetime(2026, 1, 1)

categories = {
    "Accounting Integration": [
        "Invoice sync failure",
        "Payment sync failure",
        "Duplicate accounting record",
        "Tax mapping error",
        "Customer mapping error"
    ],
    "VoIP": [
        "Outbound call failure",
        "Inbound call failure",
        "Call quality issue",
        "Phone registration failure",
        "Dropped calls"
    ],
    "SMS": [
        "SMS delivery failure",
        "Inbound SMS missing",
        "Outbound SMS delayed",
        "Invalid phone number format",
        "SMS provider rejection"
    ],
    "Authentication": [
        "User login failure",
        "Expired integration token",
        "Permission error",
        "API authentication failure"
    ]
}

support_groups = [
    "Tier 1 Support",
    "Integration Support",
    "VoIP Support",
    "Platform Engineering"
]

priorities = ["P1", "P2", "P3", "P4"]

sla_hours = {
    "P1": 4,
    "P2": 8,
    "P3": 24,
    "P4": 48
}

statuses = [
    "Open",
    "In Progress",
    "Resolved",
    "Waiting on Customer",
    "Escalated"
]

root_causes = {
    "Accounting Integration": [
        "Invalid field mapping",
        "Expired accounting token",
        "Duplicate sync retry",
        "Incorrect customer identifier",
        "Tax configuration mismatch"
    ],
    "VoIP": [
        "SIP registration failure",
        "Network latency",
        "Carrier routing issue",
        "Firewall restriction",
        "Device configuration issue"
    ],
    "SMS": [
        "Carrier rejection",
        "Invalid destination number",
        "Provider delay",
        "Messaging configuration error",
        "Blocked sender"
    ],
    "Authentication": [
        "Expired credentials",
        "Permission mismatch",
        "Invalid API token",
        "User configuration issue"
    ]
}

rows = []

for i in range(1, NUM_TICKETS + 1):
    category = random.choice(list(categories.keys()))
    issue_type = random.choice(categories[category])

    priority = random.choices(
        priorities,
        weights=[8, 22, 45, 25],
        k=1
    )[0]

    created_at = START_DATE + timedelta(
        days=random.randint(0, 240),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )

    status = random.choices(
        statuses,
        weights=[15, 20, 45, 12, 8],
        k=1
    )[0]

    # Simulate age/resolution time
    if status == "Resolved":
        resolution_hours = round(
            random.uniform(1, 65),
            1
        )
        resolved_at = created_at + timedelta(
            hours=resolution_hours
        )
    else:
        resolution_hours = None
        resolved_at = None

    assigned_group = random.choice(support_groups)

    # More realistic assignment tendency
    if category == "Accounting Integration":
        assigned_group = random.choice([
            "Integration Support",
            "Tier 1 Support",
            "Platform Engineering"
        ])
    elif category in ["VoIP", "SMS"]:
        assigned_group = random.choice([
            "VoIP Support",
            "Tier 1 Support",
            "Platform Engineering"
        ])

    customer_id = f"CUST-{random.randint(1, 75):03d}"

    error_code = random.choice([
        "SYNC-400",
        "SYNC-401",
        "SYNC-409",
        "VOIP-408",
        "VOIP-503",
        "SMS-400",
        "SMS-429",
        "AUTH-401",
        "AUTH-403",
        "NONE"
    ])

    rows.append({
        "ticket_id": f"TKT-{i:04d}",
        "customer_id": customer_id,
        "category": category,
        "issue_type": issue_type,
        "priority": priority,
        "status": status,
        "assigned_group": assigned_group,
        "created_at": created_at.strftime("%Y-%m-%d %H:%M:%S"),
        "resolved_at": (
            resolved_at.strftime("%Y-%m-%d %H:%M:%S")
            if resolved_at else ""
        ),
        "resolution_hours": resolution_hours,
        "sla_target_hours": sla_hours[priority],
        "error_code": error_code,
        "root_cause": random.choice(root_causes[category]),
        "customer_impact": random.choice([
            "Unable to complete workflow",
            "Delayed workflow",
            "Intermittent issue",
            "Minor inconvenience"
        ])
    })

tickets = pd.DataFrame(rows)

# -----------------------------------------------------
# Inject several deliberate high-interest scenarios
# -----------------------------------------------------

# Long-running P1
tickets.loc[4, "priority"] = "P1"
tickets.loc[4, "status"] = "Open"
tickets.loc[4, "sla_target_hours"] = 4

# Repeated accounting sync errors
for idx in [14, 31, 47, 66, 89]:
    tickets.loc[idx, "category"] = "Accounting Integration"
    tickets.loc[idx, "issue_type"] = "Invoice sync failure"
    tickets.loc[idx, "error_code"] = "SYNC-409"
    tickets.loc[idx, "root_cause"] = "Duplicate sync retry"

# Repeated VoIP issue
for idx in [18, 42, 73, 104, 131]:
    tickets.loc[idx, "category"] = "VoIP"
    tickets.loc[idx, "issue_type"] = "Phone registration failure"
    tickets.loc[idx, "error_code"] = "VOIP-503"
    tickets.loc[idx, "root_cause"] = "SIP registration failure"

# Repeated SMS issue
for idx in [26, 58, 81, 117]:
    tickets.loc[idx, "category"] = "SMS"
    tickets.loc[idx, "issue_type"] = "SMS delivery failure"
    tickets.loc[idx, "error_code"] = "SMS-429"
    tickets.loc[idx, "root_cause"] = "Provider delay"

tickets.to_csv(
    "data/raw/support_tickets_raw.csv",
    index=False
)

print("Support-ticket dataset created successfully.")
print()
print(f"Tickets created: {len(tickets)}")
print()
print("Category distribution:")
print(tickets["category"].value_counts())
print()
print("Priority distribution:")
print(tickets["priority"].value_counts())
print()
print("Created: data/raw/support_tickets_raw.csv")
