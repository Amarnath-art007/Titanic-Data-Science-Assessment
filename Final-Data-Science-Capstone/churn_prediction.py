
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, confusion_matrix, classification_report,
    roc_auc_score, roc_curve
)

os.makedirs("models", exist_ok=True)
os.makedirs("reports", exist_ok=True)
os.makedirs("visualizations", exist_ok=True)

df = pd.read_csv("data/cleaned_customer_churn.csv")

X = df.drop(columns=["Churn", "ChurnFlag"])
y = df["ChurnFlag"]

X = pd.get_dummies(X, drop_first=True)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=2000, random_state=42)
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42
    )
}

results = []
trained_models = {}
reports = []

plt.figure(figsize=(8, 6))

for name, model in models.items():

    print("Training:", name)

    model.fit(X_train, y_train)

    pred = model.predict(X_test)
    prob = model.predict_proba(X_test)[:, 1]

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(y_test, pred),
        "Recall": recall_score(y_test, pred),
        "F1 Score": f1_score(y_test, pred),
        "ROC AUC": roc_auc_score(y_test, prob)
    })

    trained_models[name] = model

    report = classification_report(y_test, pred)
    reports.append(name + "\n" + report)
    print(report)

    fpr, tpr, _ = roc_curve(y_test, prob)
    plt.plot(fpr, tpr, label=name)

plt.plot([0, 1], [0, 1], linestyle="--")
plt.xlabel("False Positive Rate")
plt.ylabel("True Positive Rate")
plt.title("ROC Curve Comparison")
plt.legend()
plt.tight_layout()
plt.savefig("visualizations/roc_curve.png", dpi=300)
plt.close()

results_df = pd.DataFrame(results)

results_df.to_csv(
    "reports/model_performance.csv", index=False
)

print(results_df.to_string(index=False))

results_df.set_index("Model").plot(
    kind="bar", figsize=(10, 6)
)

plt.title("Model Performance Comparison")
plt.ylabel("Score")
plt.ylim(0, 1)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("visualizations/model_comparison.png", dpi=300)
plt.close()

best_name = results_df.loc[
    results_df["F1 Score"].idxmax(), "Model"
]

best_model = trained_models[best_name]

joblib.dump(
    {
        "model": best_model,
        "features": X.columns.tolist()
    },
    "models/best_churn_model.pkl"
)

plt.figure(figsize=(6, 5))

sns.heatmap(
    confusion_matrix(y_test, best_model.predict(X_test)),
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["No Churn", "Churn"],
    yticklabels=["No Churn", "Churn"]
)

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Confusion Matrix - " + best_name)
plt.tight_layout()
plt.savefig("visualizations/confusion_matrix.png", dpi=300)
plt.close()

importance = pd.Series(
    trained_models["Random Forest"].feature_importances_,
    index=X.columns
).nlargest(10)

plt.figure(figsize=(9, 6))
importance.sort_values().plot(kind="barh")
plt.title("Top 10 Important Features")
plt.xlabel("Feature Importance")
plt.tight_layout()
plt.savefig("visualizations/feature_importance.png", dpi=300)
plt.close()

with open("reports/model_evaluation.txt", "w") as file:
    file.write("\n\n".join(reports))
    file.write("\nBest Model: " + best_name)

print("\nBest Model:", best_name)
print("Machine Learning Completed Successfully!")
