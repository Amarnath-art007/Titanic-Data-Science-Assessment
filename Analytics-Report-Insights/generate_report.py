
from docx import Document
from docx.shared import Inches, Pt
import pandas as pd
from pathlib import Path

df = pd.read_csv("data/sales_data.csv").dropna(axis=1, how="all")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

doc = Document()
doc.styles["Normal"].font.name = "Calibri"
doc.styles["Normal"].font.size = Pt(11)

doc.add_heading("Retail Sales Analytics Report", 0)
doc.add_paragraph("Analytics Report & Insights Documentation")
doc.add_paragraph("Prepared by: Thiruvaipati Amarnath")
doc.add_paragraph("Reporting Period: 5–24 January 2026")

# Read previously completed documentation
def add_markdown(filename, skip_title=False):
    for line in Path(filename).read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("# ") and skip_title:
            continue
        if line.startswith("#"):
            level = min(len(line) - len(line.lstrip("#")), 3)
            doc.add_heading(line.lstrip("#").strip(), level)
        elif line.startswith("- "):
            doc.add_paragraph(line[2:], style="List Bullet")
        elif not line.startswith("|"):
            doc.add_paragraph(line)

# Objective 1
add_markdown("business_objectives.md", skip_title=True)

# Objective 2
doc.add_heading("2. Analyze Data & Identify Findings", 1)

doc.add_paragraph(
    "The dataset contains 20 transactions and 8 valid source "
    "columns after removing four empty columns. "
    "No missing values or duplicate records were identified."
)

table = doc.add_table(rows=1, cols=2)
table.style = "Light Shading Accent 1"
table.rows[0].cells[0].text = "Key Performance Indicator"
table.rows[0].cells[1].text = "Value"

metrics = [
    ("Total Revenue", f'{df["Revenue"].sum():,.0f}'),
    ("Total Orders", str(df["OrderID"].nunique())),
    ("Total Units Sold", str(df["Quantity"].sum())),
    ("Average Order Value",
     f'{df["Revenue"].sum()/df["OrderID"].nunique():,.0f}')
]

for name, value in metrics:
    cells = table.add_row().cells
    cells[0].text = name
    cells[1].text = value

for column in ["Product", "Category", "Region", "Salesperson"]:
    doc.add_heading(f"Revenue by {column}", 2)

    table = doc.add_table(rows=1, cols=3)
    table.style = "Light Shading Accent 1"
    table.rows[0].cells[0].text = column
    table.rows[0].cells[1].text = "Revenue"
    table.rows[0].cells[2].text = "Contribution"

    results = df.groupby(column)["Revenue"].sum()
    results = results.sort_values(ascending=False)

    for name, revenue in results.items():
        cells = table.add_row().cells
        cells[0].text = str(name)
        cells[1].text = f"{revenue:,.0f}"
        cells[2].text = f'{revenue/df["Revenue"].sum():.2%}'

doc.add_heading("Trends and Relationships", 2)
doc.add_paragraph(
    "Daily revenue fluctuated throughout the reporting period. "
    "The highest daily revenue was 110,000 on both 5 and "
    "17 January. The lowest was 2,500 on 6 January."
)

doc.add_paragraph(
    "Unit price and revenue showed a positive correlation "
    "of 0.902. Quantity and revenue showed a negative "
    "correlation of -0.498. These relationships do not "
    "establish causation."
)

# Objective 3
doc.add_page_break()
doc.add_heading("3. Meaningful Visualizations", 1)

doc.add_picture(
    "visualizations/sales_dashboard.png",
    width=Inches(6)
)

doc.add_paragraph(
    "Figure 1: Retail Sales Analytics Dashboard. "
    "The dashboard presents key performance indicators, "
    "product revenue, category contribution, regional "
    "performance, daily trends and salesperson revenue."
)

# Objective 4
add_markdown("business_insights.md")

# Objectives 5 and 6
doc.add_heading("5. Executive Summary", 1)

doc.add_paragraph(
    "The analysis evaluated 20 retail sales transactions "
    "with total revenue of 556,100, 70 units sold and "
    "an average order value of 27,805. Laptops contributed "
    "59.34% of revenue, electronics contributed 90.27%, "
    "and the South region contributed 55.03%. "
    "The findings highlight revenue concentration and "
    "opportunities to improve product and regional sales."
)

doc.add_heading("6. Actionable Recommendations", 1)

table = doc.add_table(rows=1, cols=4)
table.style = "Light Shading Accent 1"

headers = ["Recommendation", "Evidence", "Priority", "Next Action"]

for i, header in enumerate(headers):
    table.rows[0].cells[i].text = header

recommendations = [
    ["Maintain laptop availability", "59.34% of revenue",
     "High", "Review inventory requirements"],
    ["Investigate North region sales", "Revenue of 31,700",
     "High", "Review demand and product mix"],
    ["Test accessory bundles", "9.73% of revenue",
     "Medium", "Pilot bundle offers"],
    ["Reduce revenue concentration", "90.27% from electronics",
     "Medium", "Evaluate category opportunities"],
    ["Monitor sales performance", "Fluctuating daily revenue",
     "Medium", "Review KPIs weekly"]
]

for recommendation in recommendations:
    cells = table.add_row().cells
    for i, value in enumerate(recommendation):
        cells[i].text = value

doc.add_heading("Conclusion", 2)
doc.add_paragraph(
    "The report provides data-driven insights and practical "
    "recommendations for retail sales improvement. "
    "Findings are limited to the 20 available transactions. "
    "Additional data is required before making long-term "
    "business decisions."
)

doc.save("Retail_Sales_Analytics_Report.docx")

print("Final Word report created successfully!")
