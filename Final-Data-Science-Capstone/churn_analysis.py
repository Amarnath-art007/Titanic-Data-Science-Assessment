
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("visualizations", exist_ok=True)

# Load dataset
df = pd.read_csv("data/customer_churn.csv")

print("Original Dataset Shape:", df.shape)
print(df.head())
print(df.info())
print(df.describe())

# Data cleaning
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"], errors="coerce"
)

df["TotalCharges"] = df["TotalCharges"].fillna(
    df["TotalCharges"].median()
)

df = df.drop_duplicates()
df = df.drop(columns=["customerID"])

# Feature engineering
df["TenureGroup"] = pd.cut(
    df["tenure"],
    bins=[-1, 12, 24, 48, 72],
    labels=["0-12", "13-24", "25-48", "49-72"]
)

df["ChurnFlag"] = df["Churn"].map(
    {"Yes": 1, "No": 0}
)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nChurn Rate:", round(df["ChurnFlag"].mean() * 100, 2), "%")

# Save cleaned dataset
df.to_csv("data/cleaned_customer_churn.csv", index=False)
df.to_excel("data/cleaned_customer_churn.xlsx", index=False)

sns.set_theme(style="whitegrid")

# 1. Customer churn distribution
plt.figure(figsize=(7, 5))
sns.countplot(data=df, x="Churn", hue="Churn", legend=False)
plt.title("Customer Churn Distribution")
plt.tight_layout()
plt.savefig("visualizations/churn_distribution.png", dpi=300)
plt.close()

# 2. Churn by contract type
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Contract", y="ChurnFlag")
plt.title("Churn Rate by Contract Type")
plt.ylabel("Churn Rate")
plt.tight_layout()
plt.savefig("visualizations/contract_churn.png", dpi=300)
plt.close()

# 3. Monthly charges and churn
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x="Churn", y="MonthlyCharges")
plt.title("Monthly Charges vs Customer Churn")
plt.tight_layout()
plt.savefig("visualizations/monthly_charges.png", dpi=300)
plt.close()

# 4. Customer tenure and churn
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="tenure", hue="Churn", multiple="stack")
plt.title("Customer Tenure and Churn")
plt.tight_layout()
plt.savefig("visualizations/tenure_churn.png", dpi=300)
plt.close()

# 5. Correlation heatmap
plt.figure(figsize=(8, 6))
sns.heatmap(
    df.select_dtypes(include=np.number).corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig("visualizations/correlation_heatmap.png", dpi=300)
plt.close()

# 6. Internet service and churn
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="InternetService", y="ChurnFlag")
plt.title("Churn Rate by Internet Service")
plt.ylabel("Churn Rate")
plt.tight_layout()
plt.savefig("visualizations/internet_service_churn.png", dpi=300)
plt.close()

# Statistical analysis
print("\nChurn Rate by Contract:")
print(df.groupby("Contract")["ChurnFlag"].mean() * 100)

print("\nChurn Rate by Internet Service:")
print(df.groupby("InternetService")["ChurnFlag"].mean() * 100)

print("\nData Cleaning and EDA Completed Successfully!")
