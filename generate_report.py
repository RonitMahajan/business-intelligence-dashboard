from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Image, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet
import os

# File path
file_path = "reports/Business_Intelligence_Report.pdf"

# Create document
doc = SimpleDocTemplate(file_path, pagesize=A4)
styles = getSampleStyleSheet()
elements = []

# Title
elements.append(Paragraph("Business Intelligence Dashboard Report", styles["Title"]))
elements.append(Spacer(1, 20))

# Overview
elements.append(Paragraph("Project Overview", styles["Heading2"]))
elements.append(Paragraph(
    "This report presents business performance analysis using automated data processing and visualization.",
    styles["Normal"]
))
elements.append(Spacer(1, 15))

# Load KPI
kpi_file = "reports/kpi_report.txt"

if os.path.exists(kpi_file):
    elements.append(Paragraph("Key Performance Indicators", styles["Heading2"]))

    with open(kpi_file, "r") as f:
        for line in f:
            elements.append(Paragraph(line.strip(), styles["Normal"]))
            elements.append(Spacer(1, 5))

elements.append(PageBreak())

# Charts
elements.append(Paragraph("Sales Analysis Charts", styles["Heading2"]))
elements.append(Spacer(1, 15))

charts = [
    "reports/monthly_sales.png",
    "reports/region_sales.png",
    "reports/top_dealers.png"
]

for chart in charts:
    if os.path.exists(chart):
        elements.append(Image(chart, width=400, height=250))
        elements.append(Spacer(1, 20))

# Build PDF
doc.build(elements)

print("PDF Report generated successfully!")
