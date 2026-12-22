
import pandas as pd
import os
from docx import Document
from docx.shared import Inches
from pptx import Presentation
from pptx.util import Inches as PPTInches

os.makedirs("reports", exist_ok=True)

# Load project results
df = pd.read_csv("data/cleaned_customer_churn.csv")
results = pd.read_csv("reports/model_performance.csv")

best = results.loc[results["F1 Score"].idxmax()]
churn_rate = df["ChurnFlag"].mean() * 100

contract = df.groupby("Contract")["ChurnFlag"].mean() * 100
internet = df.groupby("InternetService")["ChurnFlag"].mean() * 100

# Business insights
insights = [
    f"Total customers analyzed: {len(df)}.",
    f"Overall customer churn rate: {churn_rate:.2f}%.",
    f"Highest churn contract: {contract.idxmax()} "
    f"({contract.max():.2f}%).",
    f"Highest churn internet service: {internet.idxmax()} "
    f"({internet.max():.2f}%).",
    f"Best evaluated model: {best['Model']}.",
    f"Model accuracy: {best['Accuracy']:.2%}.",
    f"Model F1 score: {best['F1 Score']:.2%}."
]

recommendations = [
    "Offer attractive long-term contract plans.",
    "Provide personalized offers to high-risk customers.",
    "Improve customer support and service quality.",
    "Review pricing plans and customer satisfaction.",
    "Monitor customer churn predictions regularly."
]

limitations = [
    "The dataset represents a single telecom business.",
    "Customer behavior may change over time.",
    "Class imbalance can affect model performance.",
    "Predictions do not establish causal relationships.",
    "Independent validation is needed before deployment."
]

# Save business insights
with open("reports/business_insights.md", "w",
          encoding="utf-8") as file:

    file.write("# Business Insights\n\n")

    for item in insights:
        file.write("- " + item + "\n")

    file.write("\n# Recommendations\n\n")

    for item in recommendations:
        file.write("- " + item + "\n")

    file.write("\n# Limitations\n\n")

    for item in limitations:
        file.write("- " + item + "\n")

# Generate Word report
doc = Document()

doc.add_heading(
    "Customer Churn Prediction and Business Analytics", 0
)

doc.add_paragraph("Final Data Science Capstone Project")
doc.add_paragraph("Prepared by: Thiruvaipati Amarnath")

doc.add_heading("1. Introduction", level=1)

doc.add_paragraph(
    "This project focuses on identifying customers who are "
    "likely to discontinue telecom services. Data science "
    "and machine learning techniques are used to understand "
    "customer behavior and support business decisions."
)

doc.add_heading("2. Problem Statement and Objectives", level=1)

doc.add_paragraph(
    "The objective is to analyze customer information, "
    "identify churn patterns, develop prediction models "
    "and recommend strategies to improve customer retention."
)

doc.add_heading("3. Dataset and Methodology", level=1)

doc.add_paragraph(
    "The IBM Telco Customer Churn dataset was used. "
    "Data preparation included missing value treatment, "
    "duplicate removal, categorical encoding and feature "
    "engineering. Exploratory data analysis was performed "
    "using statistical summaries and visualizations."
)

doc.add_heading("4. Machine Learning Techniques", level=1)

doc.add_paragraph(
    "Logistic Regression and Random Forest models were "
    "trained using an 80:20 train-test split. Model "
    "performance was evaluated using accuracy, precision, "
    "recall, F1 score and ROC AUC."
)

doc.add_heading("5. Model Performance", level=1)

table = doc.add_table(rows=1, cols=len(results.columns))
table.style = "Table Grid"

for i, column in enumerate(results.columns):
    table.rows[0].cells[i].text = column

for _, row in results.iterrows():
    cells = table.add_row().cells

    for i, value in enumerate(row):
        cells[i].text = (
            f"{value:.4f}"
            if isinstance(value, float)
            else str(value)
        )

doc.add_heading("6. Business Insights", level=1)

for item in insights:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("7. Data Visualizations", level=1)

for filename in sorted(os.listdir("visualizations")):

    if filename.endswith(".png"):
        title = filename.replace(".png", "")
        title = title.replace("_", " ").title()

        doc.add_heading(title, level=2)
        doc.add_picture(
            "visualizations/" + filename,
            width=Inches(5.8)
        )

doc.add_heading("8. Business Recommendations", level=1)

for item in recommendations:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("9. Limitations", level=1)

for item in limitations:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("10. Conclusion", level=1)

doc.add_paragraph(
    f"The project successfully applied data analysis and "
    f"machine learning techniques to customer churn prediction. "
    f"{best['Model']} achieved the highest evaluated F1 score "
    f"of {best['F1 Score']:.2%}. The findings can support "
    f"customer retention planning and business decision-making."
)

doc.save("reports/Final_Capstone_Report.docx")

# Generate PowerPoint presentation
prs = Presentation()

def add_slide(title, points):
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = title
    slide.placeholders[1].text = "\n".join(points)

def add_image_slide(title, filename):
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = title

    slide.shapes.add_picture(
        "visualizations/" + filename,
        PPTInches(1.8),
        PPTInches(1.4),
        width=PPTInches(6.4)
    )

slide = prs.slides.add_slide(prs.slide_layouts[0])
slide.shapes.title.text = "Customer Churn Prediction"
slide.placeholders[1].text = (
    "Final Data Science Capstone Project\n"
    "Thiruvaipati Amarnath"
)

add_slide("Problem Statement", [
    "Identify customers likely to discontinue services.",
    "Understand major customer churn factors.",
    "Improve customer retention through data science."
])

add_slide("Dataset and Methodology", [
    "IBM Telco Customer Churn dataset",
    f"Total records analyzed: {len(df)}",
    "Data cleaning and feature engineering",
    "Exploratory data analysis",
    "Machine learning and model evaluation"
])

add_slide("Machine Learning Models", [
    "Logistic Regression",
    "Random Forest",
    "80:20 train-test split",
    "Accuracy, Precision, Recall, F1 and ROC AUC"
])

add_image_slide(
    "Customer Churn Distribution",
    "churn_distribution.png"
)

add_image_slide(
    "Churn by Contract Type",
    "contract_churn.png"
)

add_image_slide(
    "Model Performance Comparison",
    "model_comparison.png"
)

add_image_slide(
    "Confusion Matrix",
    "confusion_matrix.png"
)

add_image_slide(
    "ROC Curve Comparison",
    "roc_curve.png"
)

add_image_slide(
    "Important Customer Features",
    "feature_importance.png"
)

add_slide("Business Insights", insights)
add_slide("Business Recommendations", recommendations)
add_slide("Project Limitations", limitations)

add_slide("Conclusion", [
    f"Best evaluated model: {best['Model']}",
    f"Accuracy: {best['Accuracy']:.2%}",
    f"F1 Score: {best['F1 Score']:.2%}",
    "Data-driven customer retention strategies."
])

prs.save("reports/Final_Capstone_Presentation.pptx")

print("\nBUSINESS INSIGHTS")
for item in insights:
    print(item)

print("\nWord Report Generated Successfully!")
print("PowerPoint Generated Successfully!")
print("Business Insights Generated Successfully!")
print("CAPSTONE PROJECT COMPLETED!")
