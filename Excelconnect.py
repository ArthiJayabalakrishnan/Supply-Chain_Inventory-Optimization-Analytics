import pandas as pd
import numpy as np
import os
# DATASET PATH
file_path = r"C:\Users\hp\Desktop\Supply_chain Project\Supply Project 2.csv"

# CONNECT EXCEL / CSV
try:
    if file_path.endswith(".csv"):
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)

    print("Excel Connected Successfully")
except Exception as e:
    print("Connection Error:", e)
    raise SystemExit

# DATASET INFORMATION
print("\nSUPPLY CHAIN DATASET")
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# STEP 4 - COLUMN INFORMATION
print("\nColumn Names")
print(df.columns.tolist())

# STEP 5 - FIRST RECORDS
print("\nFirst 5 Records")
print(df.head())

# STEP 6 - LAST RECORDS
print("\nLast 5 Records")
print(df.tail())

# STEP 7 - DATA TYPES
print("\nData Types")
print(df.dtypes)

# STEP 8 - DATA INFORMATION
print("\nDataset Information")
df.info()

# STEP 9 - NULL VALUE CHECK
print("\nNull Values")
print(df.isnull().sum())

# STEP 10 - DUPLICATE CHECK
print("\nDuplicate Records")
print(df.duplicated().sum())

# STEP 11 - REMOVE DUPLICATES
df = df.drop_duplicates()

# STEP 12 - CLEAN COLUMN NAMES
df.columns = df.columns.str.strip()

# STEP 13 - NUMERIC CONVERSION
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

# DATE CONVERSION
if "OrderDate" in df.columns:
    df["OrderDate"] = pd.to_datetime(
        df["OrderDate"], errors="coerce"
    )

# MISSING VALUE REPORT
print("\nMissing Value Report")
print(df.isnull().sum())

# STEP 16 - STATISTICAL ANALYSIS
print("\nStatistical Analysis")
print(df.describe())

# ORDER ANALYSIS
if "OrderQuantity" in df.columns:
    print("\nTotal Orders Quantity:",
          df["OrderQuantity"].sum())

    print("Average Order Quantity:",
          df["OrderQuantity"].mean())

# COST ANALYSIS
if "UnitCost" in df.columns:
    print("\nTotal Unit Cost:",
          df["UnitCost"].sum())

# PRICE ANALYSIS

if "UnitPrice" in df.columns:
    print("\nTotal Unit Price:",
          df["UnitPrice"].sum())

# REVENUE ANALYSIS
if "OrderQuantity" in df.columns and "UnitPrice" in df.columns:
    df["Revenue"] = (
        df["OrderQuantity"] * df["UnitPrice"]
    )
    print("\nTotal Revenue:",
          df["Revenue"].sum())

# PROFIT ANALYSIS
if "Revenue" in df.columns and "UnitCost" in df.columns:
    df["Cost"] = df["OrderQuantity"] * df["UnitCost"]

    df["GrossProfit"] = df["Revenue"] - df["Cost"]

    print("\nGross Profit:",
          df["GrossProfit"].sum())

# REGION ANALYSIS
if "Region" in df.columns:
    print("\nRegion Analysis")
    print(df["Region"].value_counts())

# CATEGORY ANALYSIS
if "ProductCategory" in df.columns:
    print("\nProduct Category Analysis")
    print(df["ProductCategory"].value_counts())

# WAREHOUSE ANALYSIS
if "Warehouse" in df.columns:
    print("\nWarehouse Analysis")
    print(df["Warehouse"].value_counts())

# SUPPLIER ANALYSIS
if "SupplierID" in df.columns:
    print("\nSupplier Analysis")
    print(df["SupplierID"].value_counts())

# STOCK ANALYSIS
if "CurrentStock" in df.columns:
    print("\nTotal Current Stock:",
          df["CurrentStock"].sum())

# RETURN ANALYSIS
if "ReturnFlag" in df.columns:
    print("\nReturn Analysis")
    print(df["ReturnFlag"].value_counts())

# MONTHLY ANALYSIS
if "OrderDate" in df.columns:
    monthly = df.groupby(
        df["OrderDate"].dt.to_period("M")
    ).size()

    print("\nMonthly Orders")
    print(monthly)

# SAVE CLEANED DATA
df.to_csv(
    "supply_chain_cleaned.csv",
    index=False
)

# SAVE EXCEL REPORT
df.to_excel(
    "supply_chain_excel_report.xlsx",
    index=False
)

# FINAL OUTPUT
print("\nExcel Analysis Completed")
print("Cleaned CSV Saved")
print("Excel Report Saved")
print("Total Records:", len(df))