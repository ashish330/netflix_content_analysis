from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

pdf_path = "Netflix_Analysis_Report.pdf"
doc = SimpleDocTemplate(pdf_path)

styles = getSampleStyleSheet()
content = []

content.append(Paragraph("Netflix Content Analysis Report", styles["Title"]))
content.append(Spacer(1, 12))

content.append(Paragraph("Key Insights", styles["Heading2"]))
content.append(Spacer(1, 8))

insights = [
    "Netflix has more Movies than TV Shows.",
    "United States is the top content-producing country.",
    "TV-MA is the most common rating.",
    "Drama is one of the most frequent genres.",
    "Content production increased significantly after 2015."
]

for i in insights:
    content.append(Paragraph("• " + i, styles["BodyText"]))
    content.append(Spacer(1, 6))

content.append(Spacer(1, 12))

content.append(Paragraph("Conclusion", styles["Heading2"]))
content.append(Spacer(1, 8))

content.append(Paragraph(
    "This report summarizes key trends in Netflix content distribution and provides useful business insights.",
    styles["BodyText"]
))

doc.build(content)

print("Report generated successfully!")
