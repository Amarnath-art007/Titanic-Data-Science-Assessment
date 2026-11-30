"""Titanic Data Science Fundamentals Assessment.
Run: python titanic_analysis.py
Input: Titanic_Dataset.xlsx in the same folder.
Outputs: Titanic_Cleaned.csv, Titanic_Cleaned.xlsx, and chart PNGs in charts/.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE = Path(__file__).resolve().parent
CHARTS = BASE / "charts"
CHARTS.mkdir(exist_ok=True)
sns.set_theme(style="whitegrid")

# 1. Load and explore
df = pd.read_excel(BASE / "Titanic_Dataset.xlsx")
print("Shape:", df.shape)
print("\nFirst five rows:\n", df.head())
print("\nData types:\n", df.dtypes)
print("\nSummary:\n", df.describe(include="all"))
print("\nMissing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print("\nSurvival percentage:", df["Survived"].mean() * 100)
print("\nSurvival by gender (%):\n", df.groupby("Sex")["Survived"].mean() * 100)
print("\nSurvival by class (%):\n", df.groupby("Pclass")["Survived"].mean() * 100)

# 2. Clean missing values
df["Age"] = df["Age"].fillna(df["Age"].median())
df["Cabin"] = df["Cabin"].fillna("Unknown")
df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])
print("\nMissing values after cleaning:\n", df.isnull().sum())
print("Total missing:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())

# 3. Outlier detection (identify, do not remove)
def iqr_outliers(series):
    q1, q3 = series.quantile([0.25, 0.75])
    iqr = q3 - q1
    lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    return lower, upper, series[(series < lower) | (series > upper)]

for column in ["Age", "Fare"]:
    low, high, outliers = iqr_outliers(df[column])
    print(f"{column} IQR bounds: {low:.2f} to {high:.2f}; outliers: {len(outliers)}")
    plt.figure(figsize=(7, 4))
    sns.boxplot(x=df[column])
    plt.title(f"{column} Outliers")
    plt.tight_layout()
    plt.savefig(CHARTS / f"{column.lower()}_outliers.png", dpi=150)
    plt.close()

# 4. Derived feature and cleaned data exports
df["FamilySize"] = df["SibSp"] + df["Parch"] + 1
df.to_csv(BASE / "Titanic_Cleaned.csv", index=False)
df.to_excel(BASE / "Titanic_Cleaned.xlsx", index=False)

# 5. Visualizations
plots = [
    ("01_survival_count.png", lambda: sns.countplot(x="Survived", data=df), "Survival Count", "Survival (0 = No, 1 = Yes)", "Passengers"),
    ("02_survival_by_gender.png", lambda: sns.countplot(x="Sex", hue="Survived", data=df), "Survival by Gender", "Gender", "Passengers"),
    ("03_survival_by_class.png", lambda: sns.countplot(x="Pclass", hue="Survived", data=df), "Survival by Passenger Class", "Passenger Class", "Passengers"),
    ("05_survival_by_embarked.png", lambda: sns.countplot(x="Embarked", hue="Survived", data=df), "Survival by Embarked Location", "Embarked (C/Q/S)", "Passengers"),
    ("07_survival_by_family_size.png", lambda: sns.countplot(x="FamilySize", hue="Survived", data=df), "Survival by Family Size", "Family Size", "Passengers"),
]
for filename, draw, title, xlabel, ylabel in plots:
    plt.figure(figsize=(8, 5))
    draw()
    plt.title(title); plt.xlabel(xlabel); plt.ylabel(ylabel)
    plt.tight_layout(); plt.savefig(CHARTS / filename, dpi=150); plt.close()

plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Age", bins=30, kde=True)
plt.title("Age Distribution of Passengers"); plt.tight_layout()
plt.savefig(CHARTS / "04_age_distribution.png", dpi=150); plt.close()

plt.figure(figsize=(8, 5))
sns.boxplot(x="Survived", y="Fare", data=df)
plt.title("Fare Distribution by Survival"); plt.tight_layout()
plt.savefig(CHARTS / "06_fare_by_survival.png", dpi=150); plt.close()

plt.figure(figsize=(8, 5))
sns.violinplot(x="Survived", y="Age", hue="Sex", data=df)
plt.title("Age Distribution by Survival and Gender"); plt.tight_layout()
plt.savefig(CHARTS / "08_age_survival_gender.png", dpi=150); plt.close()

plt.figure(figsize=(7, 5))
(df.groupby("Pclass")["Survived"].mean() * 100).plot(kind="bar")
plt.title("Survival Rate by Passenger Class"); plt.xlabel("Passenger Class")
plt.ylabel("Survival Rate (%)"); plt.xticks(rotation=0); plt.tight_layout()
plt.savefig(CHARTS / "09_survival_rate_by_class.png", dpi=150); plt.close()

plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Correlation Heatmap"); plt.tight_layout()
plt.savefig(CHARTS / "10_correlation_heatmap.png", dpi=150); plt.close()

print(f"\nCompleted. Cleaned files and charts saved under: {BASE}")
