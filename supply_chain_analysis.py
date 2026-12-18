import pandas as pd
import numpy as np
import mysql.connector
import getpass
import os
import warnings
warnings.filterwarnings("ignore")
import matplotlib.pyplot as plt
import seaborn as sns
print("SUPPLY CHAIN DATA ANALYTICS PROJECT")
# Chart folder
os.makedirs("Supply_Chain_Charts", exist_ok=True)
# SQL Connection
password = getpass.getpass("Enter MySQL Password: ")
try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="supply_chain_db"
    )
    df = pd.read_sql_query(
        "SELECT * FROM supply_chain_data",
        con
    )
    con.close()
    print("SQL Connected Successfully")
    print("Total Records:", len(df))
except Exception as e:
    print("Database Error:", e)
    raise SystemExit
# Data Cleaning
df.columns = df.columns.str.strip()
df = df.drop_duplicates()
df = df.replace([np.inf, -np.inf], np.nan)
print("\nDATA CLEANING REPORT")
print("Duplicate Records Removed")
print("Null Values:")
print(df.isnull().sum())
# Numeric Conversion
numeric_columns = [
    "OrderQuantity",
    "UnitCost",
    "UnitPrice",
    "CurrentStock"
]
for col in numeric_columns:
    if col in df.columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )
# Date Conversion
if "OrderDate" in df.columns:
    df["OrderDate"] = pd.to_datetime(
        df["OrderDate"], errors="coerce"
    )
# Business Calculations
if all(c in df.columns for c in [
    "OrderQuantity", "UnitPrice", "UnitCost"
]):
    df["Revenue"] = df["OrderQuantity"] * df["UnitPrice"]
    df["TotalCost"] = df["OrderQuantity"] * df["UnitCost"]
    df["Profit"] = df["Revenue"] - df["TotalCost"]
# Overall Analysis
print("\nOVERALL BUSINESS PERFORMANCE")
print("Total Orders:",
      df["OrderID"].nunique()
      if "OrderID" in df.columns else "Not Available")
print("Total Quantity:",
      df["OrderQuantity"].sum()
      if "OrderQuantity" in df.columns else "Not Available")
print("Total Revenue:",
      df["Revenue"].sum()
      if "Revenue" in df.columns else "Not Available")
print("Total Cost:",
      df["TotalCost"].sum()
      if "TotalCost" in df.columns else "Not Available")
print("Total Profit:",
      df["Profit"].sum()
      if "Profit" in df.columns else "Not Available")
# Save Cleaned Data
df.to_csv("supply_chain_cleaned.csv", index=False)
# Chart Style
sns.set_theme(style="whitegrid")
def save_chart(name):
    plt.tight_layout()
    plt.savefig(
        os.path.join("Supply_Chain_Charts", name),
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()
    plt.close()
# Chart 1 - Monthly Revenue
if "OrderDate" in df.columns and "Revenue" in df.columns:
    monthly = (
        df.dropna(subset=["OrderDate"])
        .set_index("OrderDate")
        .resample("ME")["Revenue"]
        .sum()
    )
    plt.figure(figsize=(10, 5))
    monthly.plot(marker="o")
    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue")
    save_chart("01_Monthly_Revenue.png")
# Chart 2 - Region Revenue
if "Region" in df.columns and "Revenue" in df.columns:
    data = df.groupby("Region")["Revenue"].sum()
    plt.figure(figsize=(9, 5))
    data.plot(kind="bar", color="teal")
    plt.title("Revenue by Region")
    plt.ylabel("Revenue")
    save_chart("02_Region_Revenue.png")
# Chart 3 - Category Sales
if "ProductCategory" in df.columns:
    data = df.groupby("ProductCategory")["OrderQuantity"].sum()
    plt.figure(figsize=(9, 5))
    data.plot(kind="bar", color="orange")
    plt.title("Product Category Sales")
    plt.ylabel("Order Quantity")
    save_chart("03_Category_Sales.png")
# Chart 4 - Warehouse Stock
if "Warehouse" in df.columns and "CurrentStock" in df.columns:
    data = df.groupby("Warehouse")["CurrentStock"].sum()
    plt.figure(figsize=(9, 5))
    data.plot(kind="bar", color="purple")
    plt.title("Warehouse Stock Analysis")
    plt.ylabel("Current Stock")
    save_chart("04_Warehouse_Stock.png")
# Chart 5 - Supplier Performance
if "SupplierID" in df.columns and "Revenue" in df.columns:
    data = df.groupby("SupplierID")["Revenue"].sum().nlargest(10)
    plt.figure(figsize=(9, 5))
    data.plot(kind="bar", color="green")
    plt.title("Top 10 Supplier Performance")
    plt.ylabel("Revenue")
    save_chart("05_Supplier_Performance.png")
# Chart 6 - Shipping Mode
if "ShippingMode" in df.columns:
    data = df["ShippingMode"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(data, labels=data.index, autopct="%1.1f%%")
    plt.title("Shipping Mode Distribution")
    save_chart("06_Shipping_Mode.png")
# Chart 7 - Sales Channel
if "SalesChannel" in df.columns:
    data = df["SalesChannel"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(data, labels=data.index, autopct="%1.1f%%")
    plt.title("Sales Channel Distribution")
    save_chart("07_Sales_Channel.png")
# Chart 8 - Profit by Region
if "Region" in df.columns and "Profit" in df.columns:
    data = df.groupby("Region")["Profit"].sum()
    plt.figure(figsize=(9, 5))
    data.plot(kind="bar", color="gold")
    plt.title("Profit by Region")
    plt.ylabel("Profit")
    save_chart("08_Region_Profit.png")
# Chart 9 - Order Quantity Distribution
if "OrderQuantity" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.histplot(df["OrderQuantity"].dropna(), kde=True)
    plt.title("Order Quantity Distribution")
    save_chart("09_Quantity_Distribution.png")
# Chart 10 - Unit Cost Distribution
if "UnitCost" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.histplot(df["UnitCost"].dropna(), kde=True)
    plt.title("Unit Cost Distribution")
    save_chart("10_UnitCost_Distribution.png")
# Chart 11 - Unit Price Distribution
if "UnitPrice" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.histplot(df["UnitPrice"].dropna(), kde=True)
    plt.title("Unit Price Distribution")
    save_chart("11_UnitPrice_Distribution.png")
# Chart 12 - Cost vs Price
if "UnitCost" in df.columns and "UnitPrice" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.scatterplot(data=df, x="UnitCost", y="UnitPrice")
    plt.title("Unit Cost vs Unit Price")
    save_chart("12_Cost_vs_Price.png")
# Chart 13 - Stock vs Quantity
if "CurrentStock" in df.columns and "OrderQuantity" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.scatterplot(data=df, x="CurrentStock", y="OrderQuantity")
    plt.title("Stock vs Order Quantity")
    save_chart("13_Stock_vs_Quantity.png")
# Chart 14 - Return Analysis
if "ReturnFlag" in df.columns:
    data = df["ReturnFlag"].value_counts()
    plt.figure(figsize=(7, 7))
    plt.pie(data, labels=data.index, autopct="%1.1f%%")
    plt.title("Product Return Analysis")
    save_chart("14_Return_Analysis.png")
# Chart 15 - Profit Distribution
if "Profit" in df.columns:
    plt.figure(figsize=(9, 5))
    sns.histplot(df["Profit"].dropna(), kde=True)
    plt.title("Profit Distribution")
    save_chart("15_Profit_Distribution.png")
# Final Report
print("\nDATA ANALYTICS COMPLETED")
print("Cleaned Dataset: supply_chain_cleaned.csv")
print("Chart Folder: Supply_Chain_Charts")
print("Total Chart Files:",
      len(os.listdir("Supply_Chain_Charts")))
print("All Available Charts Generated Successfully")