
import pandas as pd
from sqlalchemy import text

from database_connection import engine

query = """
SELECT
    o.OrderID,
    o.OrderDate,
    c.CustomerName,
    c.Region,
    p.ProductName,
    p.UnitPrice,
    o.Quantity,
    (p.UnitPrice * o.Quantity) AS Revenue
FROM Orders AS o
INNER JOIN Customers AS c
    ON o.CustomerID = c.CustomerID
INNER JOIN Products AS p
    ON o.ProductID = p.ProductID
ORDER BY o.OrderDate, o.OrderID;
"""

# 1. Retrieve data from MySQL
with engine.connect() as connection:
    df = pd.read_sql(text(query), connection)

# 2. Basic dataset information
print("\n========== DATASET OVERVIEW ==========")
print("Dataset shape:", df.shape)
print("\nFirst five records:")
print(df.head())

# 3. Total revenue
total_revenue = df["Revenue"].sum()

print("\n========== OVERALL PERFORMANCE ==========")
print(f"Total revenue: ₦{total_revenue:,.2f}")
print("Total orders:", df["OrderID"].nunique())
print("Total units sold:", df["Quantity"].sum())
print(f"Average order revenue: ₦{df['Revenue'].mean():,.2f}")

# 4. Revenue by product
product_analysis = (
    df.groupby("ProductName")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Total_Quantity=("Quantity", "sum"),
        Number_of_Orders=("OrderID", "nunique")
    )
    .reset_index()
)

product_analysis["Revenue_Contribution_Percent"] = (
    product_analysis["Total_Revenue"] / total_revenue * 100
)

print("\n========== PRODUCT PERFORMANCE ==========")
print(product_analysis.to_string(index=False))

# 5. Revenue by region
region_analysis = (
    df.groupby("Region")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Number_of_Orders=("OrderID", "nunique")
    )
    .reset_index()
)

region_analysis["Revenue_Contribution_Percent"] = (
    region_analysis["Total_Revenue"] / total_revenue * 100
)

print("\n========== REGIONAL PERFORMANCE ==========")
print(region_analysis.to_string(index=False))

# 6. Revenue by customer
customer_analysis = (
    df.groupby("CustomerName")
    .agg(
        Total_Revenue=("Revenue", "sum"),
        Number_of_Orders=("OrderID", "nunique")
    )
    .reset_index()
    .sort_values("Total_Revenue", ascending=False)
)

print("\n========== CUSTOMER PERFORMANCE ==========")
print(customer_analysis.to_string(index=False))

# 7. Data quality checks
print("\n========== DATA QUALITY ==========")
print("Missing values:", df.isnull().sum().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Invalid quantities:", (df["Quantity"] <= 0).sum())
print("Invalid prices:", (df["UnitPrice"] <= 0).sum())

# 8. Export analysis results
output_folder = "output"

import os
os.makedirs(output_folder, exist_ok=True)

df.to_csv(
    f"{output_folder}/retail_sales_data.csv",
    index=False
)

product_analysis.to_csv(
    f"{output_folder}/product_analysis.csv",
    index=False
)

region_analysis.to_csv(
    f"{output_folder}/region_analysis.csv",
    index=False
)

customer_analysis.to_csv(
    f"{output_folder}/customer_analysis.csv",
    index=False
)

print("\n========== EXPORT COMPLETE ==========")
print("Four CSV files have been saved in the output folder.")