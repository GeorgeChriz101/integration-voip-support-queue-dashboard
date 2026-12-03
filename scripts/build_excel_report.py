from pathlib import Path
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.chart import BarChart, PieChart, Reference
from openpyxl.utils import get_column_letter

PROCESSED = Path("data/processed")
OUTPUT = Path("reports/integration_voip_support_queue_dashboard.xlsx")

tickets = pd.read_csv(PROCESSED / "tickets_analyzed.csv")
backlog = pd.read_csv(PROCESSED / "backlog_queue.csv")
sla_risk = pd.read_csv(PROCESSED / "sla_risk_queue.csv")
patterns = pd.read_csv(PROCESSED / "recurring_issue_patterns.csv")
groups = pd.read_csv(PROCESSED / "support_group_summary.csv")
categories = pd.read_csv(PROCESSED / "category_summary.csv")
handoff = pd.read_csv(PROCESSED / "engineering_handoff_queue.csv")

total_tickets = len(tickets)
unresolved = int((tickets["status"] != "Resolved").sum())
resolved = int((tickets["status"] == "Resolved").sum())
breached = int((tickets["sla_status"] == "Breached").sum())
at_risk = int((tickets["sla_status"] == "At Risk").sum())
critical = int((tickets["triage_band"] == "Critical").sum())
engineering_escalations = int(tickets["engineering_escalation"].sum())

resolved_rows = tickets[tickets["status"] == "Resolved"]

if not resolved_rows.empty:
    avg_resolution = round(
        resolved_rows["ticket_age_hours"].mean(), 1
    )
else:
    avg_resolution = 0

summary = pd.DataFrame([
    ["Total Tickets", total_tickets],
    ["Resolved Tickets", resolved],
    ["Unresolved Backlog", unresolved],
    ["SLA Breaches", breached],
    ["SLA At Risk", at_risk],
    ["Critical Triage Tickets", critical],
    ["Engineering Escalations", engineering_escalations],
    ["Average Resolution Hours", avg_resolution],
])

status_summary = (
    tickets["status"]
    .value_counts()
    .rename_axis("status")
    .reset_index(name="ticket_count")
)

priority_summary = (
    tickets["priority"]
    .value_counts()
    .rename_axis("priority")
    .reset_index(name="ticket_count")
)

sla_summary = (
    tickets["sla_status"]
    .value_counts()
    .rename_axis("sla_status")
    .reset_index(name="ticket_count")
)

triage_summary = (
    tickets["triage_band"]
    .value_counts()
    .rename_axis("triage_band")
    .reset_index(name="ticket_count")
)

with pd.ExcelWriter(OUTPUT, engine="openpyxl") as writer:
    summary.to_excel(
        writer,
        sheet_name="Executive Summary",
        index=False,
        header=["Metric", "Value"]
    )

    status_summary.to_excel(
        writer,
        sheet_name="Status Summary",
        index=False
    )

    priority_summary.to_excel(
        writer,
        sheet_name="Priority Summary",
        index=False
    )

    sla_summary.to_excel(
        writer,
        sheet_name="SLA Summary",
        index=False
    )

    triage_summary.to_excel(
        writer,
        sheet_name="Triage Summary",
        index=False
    )

    backlog.to_excel(
        writer,
        sheet_name="Backlog Queue",
        index=False
    )

    sla_risk.to_excel(
        writer,
        sheet_name="SLA Risk Queue",
        index=False
    )

    patterns.to_excel(
        writer,
        sheet_name="Recurring Issues",
        index=False
    )

    groups.to_excel(
        writer,
        sheet_name="Support Groups",
        index=False
    )

    categories.to_excel(
        writer,
        sheet_name="Category Summary",
        index=False
    )

    handoff.to_excel(
        writer,
        sheet_name="Engineering Handoff",
        index=False
    )

    tickets.to_excel(
        writer,
        sheet_name="All Tickets",
        index=False
    )

wb = load_workbook(OUTPUT)

header_fill = PatternFill("solid", fgColor="1F4E78")
header_font = Font(color="FFFFFF", bold=True)

high_fill = PatternFill("solid", fgColor="F4CCCC")
medium_fill = PatternFill("solid", fgColor="FFF2CC")
low_fill = PatternFill("solid", fgColor="D9EAD3")

for ws in wb.worksheets:
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for column_cells in ws.columns:
        max_len = 0
        col_letter = get_column_letter(column_cells[0].column)

        for cell in column_cells:
            if cell.value is not None:
                max_len = max(max_len, len(str(cell.value)))

        ws.column_dimensions[col_letter].width = min(
            max(max_len + 2, 12),
            45
        )

summary_ws = wb["Executive Summary"]
summary_ws.column_dimensions["A"].width = 32
summary_ws.column_dimensions["B"].width = 20

# Add status summary beneath KPI table
status_start = 12
summary_ws.cell(status_start, 1, "Ticket Status")
summary_ws.cell(status_start, 2, "Count")

for cell in summary_ws[status_start]:
    if cell.column <= 2:
        cell.fill = header_fill
        cell.font = header_font

for idx, row in status_summary.iterrows():
    summary_ws.cell(status_start + idx + 1, 1, row["status"])
    summary_ws.cell(status_start + idx + 1, 2, row["ticket_count"])

# Add category summary
category_start = 12
summary_ws.cell(category_start, 4, "Category")
summary_ws.cell(category_start, 5, "Total Tickets")

summary_ws.cell(category_start, 4).fill = header_fill
summary_ws.cell(category_start, 4).font = header_font
summary_ws.cell(category_start, 5).fill = header_fill
summary_ws.cell(category_start, 5).font = header_font

for idx, row in categories.iterrows():
    summary_ws.cell(
        category_start + idx + 1,
        4,
        row["category"]
    )
    summary_ws.cell(
        category_start + idx + 1,
        5,
        row["total_tickets"]
    )

# Status pie chart
pie = PieChart()
labels = Reference(
    summary_ws,
    min_col=1,
    min_row=status_start + 1,
    max_row=status_start + len(status_summary)
)
data = Reference(
    summary_ws,
    min_col=2,
    min_row=status_start,
    max_row=status_start + len(status_summary)
)
pie.add_data(data, titles_from_data=True)
pie.set_categories(labels)
pie.title = "Ticket Status Distribution"
pie.height = 7
pie.width = 10
summary_ws.add_chart(pie, "G2")

# Category bar chart
bar = BarChart()
data = Reference(
    summary_ws,
    min_col=5,
    min_row=category_start,
    max_row=category_start + len(categories)
)
labels = Reference(
    summary_ws,
    min_col=4,
    min_row=category_start + 1,
    max_row=category_start + len(categories)
)
bar.add_data(data, titles_from_data=True)
bar.set_categories(labels)
bar.title = "Tickets by Category"
bar.y_axis.title = "Tickets"
bar.x_axis.title = "Category"
bar.height = 7
bar.width = 11
summary_ws.add_chart(bar, "G17")

# Highlight queue risk columns
for sheet_name in ["Backlog Queue", "SLA Risk Queue", "All Tickets"]:
    ws = wb[sheet_name]

    headers = {
        cell.value: cell.column
        for cell in ws[1]
    }

    triage_col = headers.get("triage_band")
    sla_col = headers.get("sla_status")

    for row_num in range(2, ws.max_row + 1):
        if triage_col:
            triage = ws.cell(row=row_num, column=triage_col)

            if triage.value == "Critical":
                triage.fill = high_fill
            elif triage.value == "High":
                triage.fill = high_fill
            elif triage.value == "Medium":
                triage.fill = medium_fill
            elif triage.value == "Low":
                triage.fill = low_fill

        if sla_col:
            sla = ws.cell(row=row_num, column=sla_col)

            if sla.value == "Breached":
                sla.fill = high_fill
            elif sla.value == "At Risk":
                sla.fill = medium_fill
            elif sla.value in ["Met", "Within SLA"]:
                sla.fill = low_fill

wb.save(OUTPUT)

print(f"Excel dashboard created: {OUTPUT}")
print(f"Total tickets: {total_tickets}")
print(f"Backlog: {unresolved}")
print(f"SLA breaches: {breached}")
print(f"Engineering escalations: {engineering_escalations}")
