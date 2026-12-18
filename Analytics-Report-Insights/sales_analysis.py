
import pandas as pd

# Load dataset
df = pd.read_csv("data/sales_data.csv").dropna(axis=1, how="all")

# Validate dataset
print("Dataset Shape:", df.shape)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nDuplicate Records:", df.duplicated().sum())

# Convert date column
df["Date"] = pd.to_datetime(df["Date"], format="%d-%m-%Y")

# Calculate sales revenue
df["Revenue"] = df["Quantity"] * df["UnitPrice"]

# Key Performance Indicators
total_revenue = df["Revenue"].sum()
total_orders = df["OrderID"].nunique()
total_units = df["Quantity"].sum()
average_order_value = total_revenue / total_orders

print("\n--- KEY PERFORMANCE INDICATORS ---")
print(f"Total Revenue: {total_revenue:,.2f}")
print("Total Orders:", total_orders)
print("Total Units Sold:", total_units)
print(f"Average Order Value: {average_order_value:,.2f}")

# Product performance
print("\n--- PRODUCT PERFORMANCE ---")
print(df.groupby("Product")["Revenue"].sum().sort_values(ascending=False))

# Category performance
print("\n--- CATEGORY PERFORMANCE ---")
print(df.groupby("Category")["Revenue"].sum().sort_values(ascending=False))

# Regional performance
print("\n--- REGIONAL PERFORMANCE ---")
print(df.groupby("Region")["Revenue"].sum().sort_values(ascending=False))

# Salesperson performance
print("\n--- SALESPERSON PERFORMANCE ---")
print(df.groupby("Salesperson")["Revenue"].sum().sort_values(ascending=False))

# Daily sales trends
print("\n--- DAILY SALES TRENDS ---")
print(df.groupby("Date")["Revenue"].sum())

# Relationship between quantity, price and revenue
print("\n--- CORRELATION ANALYSIS ---")
print(df[["Quantity", "UnitPrice", "Revenue"]].corr().round(3))

