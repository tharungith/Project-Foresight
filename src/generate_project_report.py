from pathlib import Path
import re
import markdown
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    Table, TableStyle, PageBreak
)

ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = ROOT / "docs" / "project_report.md"
OUTPUT_FILE = ROOT / "reports" / "Project_Foresight_Report.pdf"

OUTPUT_FILE.parent.mkdir(exist_ok=True)

text = INPUT_FILE.read_text(encoding="utf-8")
html = markdown.markdown(text, extensions=["tables", "fenced_code"])

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="ReportTitle",
    parent=styles["Title"],
    fontSize=24,
    leading=30,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#17365D"),
    spaceAfter=20,
))
styles.add(ParagraphStyle(
    name="SectionHeading",
    parent=styles["Heading2"],
    textColor=colors.HexColor("#17365D"),
    spaceBefore=14,
    spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="BodyTextCustom",
    parent=styles["BodyText"],
    fontSize=9,
    leading=14,
    spaceAfter=7,
))

story = []
story.append(Paragraph("PROJECT FORESIGHT", styles["ReportTitle"]))
story.append(Paragraph(
    "Demand & Inventory Intelligence System",
    styles["Heading2"]
))
story.append(Spacer(1, 12))

for block in re.split(r"(<table>.*?</table>)", html, flags=re.S):
    if not block.strip():
        continue

    if block.startswith("<table>"):
        rows = re.findall(r"<tr>(.*?)</tr>", block, flags=re.S)
        table_data = []

        for row in rows:
            cells = re.findall(r"<t[hd][^>]*>(.*?)</t[hd]>", row, flags=re.S)
            table_data.append([
                Paragraph(cell, styles["BodyTextCustom"])
                for cell in cells
            ])

        if table_data:
            table = Table(table_data, repeatRows=1)
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#D9EAF7")),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("PADDING", (0, 0), (-1, -1), 6),
            ]))
            story.append(table)
            story.append(Spacer(1, 10))
        continue

    for item in re.findall(r"<h[1-3].*?</h[1-3]>|<p>.*?</p>|<li>.*?</li>", block, flags=re.S):
        content = re.sub(r"<[^>]+>", "", item)
        content = content.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")

        if item.startswith("<h"):
            story.append(Paragraph(content, styles["SectionHeading"]))
        elif item.startswith("<li>"):
            story.append(Paragraph("• " + content, styles["BodyTextCustom"]))
        else:
            story.append(Paragraph(content, styles["BodyTextCustom"]))

        story.append(Spacer(1, 3))

doc = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=20 * mm,
    leftMargin=20 * mm,
    topMargin=20 * mm,
    bottomMargin=20 * mm,
)

doc.build(story)

print("PDF report created successfully!")
print(f"Saved to: {OUTPUT_FILE}")