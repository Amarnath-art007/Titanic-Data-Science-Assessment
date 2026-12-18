
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
import os

# Load and prepare data
df = pd.read_csv("data/sales_data.csv").dropna(axis=1, how="all")
df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

os.makedirs("visualizations", exist_ok=True)

# Create dashboard
fig = plt.figure(figsize=(18, 12), facecolor="#f4f6f9")
gs = fig.add_gridspec(3, 4, height_ratios=[0.6, 2, 2])

fig.suptitle(
    "Retail Sales Analytics Dashboard",
    fontsize=24, fontweight="bold"
)

# KPI cards
kpis = [
    ("Total Revenue", f'{df["Revenue"].sum():,.0f}'),
    ("Total Orders", df["OrderID"].nunique()),
    ("Units Sold", df["Quantity"].sum()),
    ("Average Order Value", f'{df["Revenue"].mean():,.0f}')
]

for i, (label, value) in enumerate(kpis):
    ax = fig.add_subplot(gs[0, i])
    ax.set_facecolor("#16324F")
    ax.text(0.5, 0.68, label, ha="center",
            color="white", fontsize=13)
    ax.text(0.5, 0.28, str(value), ha="center",
            color="white", fontsize=23, fontweight="bold")
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

# Product revenue
ax1 = fig.add_subplot(gs[1, :2])
product = df.groupby("Product")["Revenue"].sum().sort_values()
product.plot(kind="barh", ax=ax1, color="#2878B5")
ax1.set_title("Revenue by Product")
ax1.set_xlabel("Revenue")
ax1.set_ylabel("")
ax1.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

# Category contribution
ax2 = fig.add_subplot(gs[1, 2])
category = df.groupby("Category")["Revenue"].sum()
category.plot(kind="pie", ax=ax2, autopct="%1.1f%%",
              colors=["#F4A261", "#2878B5"], startangle=90)
ax2.set_title("Category Contribution")
ax2.set_ylabel("")

# Regional performance
ax3 = fig.add_subplot(gs[1, 3])
region = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
region.plot(kind="bar", ax=ax3, color="#2A9D8F", rot=0)
ax3.set_title("Revenue by Region")
ax3.set_xlabel("")
ax3.set_ylabel("Revenue")
ax3.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

# Daily revenue trend
ax4 = fig.add_subplot(gs[2, :3])
daily = df.groupby("Date")["Revenue"].sum()
ax4.plot(daily.index, daily.values,
         marker="o", color="#2878B5", linewidth=2)
ax4.set_title("Daily Revenue Trend")
ax4.set_xlabel("Date")
ax4.set_ylabel("Revenue")
ax4.tick_params(axis="x", rotation=30)
ax4.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
ax4.grid(alpha=0.2)

# Salesperson performance
ax5 = fig.add_subplot(gs[2, 3])
person = df.groupby("Salesperson")["Revenue"].sum().sort_values()
person.plot(kind="barh", ax=ax5, color="#457B9D")
ax5.set_title("Salesperson Revenue")
ax5.set_xlabel("Revenue")
ax5.set_ylabel("")
ax5.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

plt.tight_layout(rect=[0, 0, 1, 0.94])

plt.savefig(
    "visualizations/sales_dashboard.png",
    dpi=300,
    bbox_inches="tight"
)

print("Dashboard created successfully!")
plt.show()
