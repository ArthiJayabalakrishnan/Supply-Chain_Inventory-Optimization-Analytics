import pandas as pd
import mysql.connector
import getpass

# STEP 1 - CSV FILE PATH

file_path = r"C:\Users\hp\Desktop\Supply_chain Project\Supply Project 2.csv"

# STEP 2 - READ CSV

df = pd.read_csv(file_path)

print("CSV Data Loaded Successfully")

# STEP 3 - MYSQL PASSWORD

password = getpass.getpass("Enter MySQL Password: ")

# STEP 4 - MYSQL CONNECTION

try:
    con = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root"
    )

    cursor = con.cursor()

    print("MySQL Connected Successfully")

except Exception as e:
    print("Connection Error:", e)
    raise SystemExit

# STEP 5 - CREATE DATABASE

cursor.execute(
    "CREATE DATABASE IF NOT EXISTS supply_chain_db"
)

cursor.execute("USE supply_chain_db")

print("Database Created Successfully")

# STEP 6 - CLOSE INITIAL CONNECTION

cursor.close()
con.close()

# STEP 7 - CONNECT DATABASE

con = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="supply_chain_db"
)

cursor = con.cursor()

# STEP 8 - CREATE TABLE FROM DATA

from sqlalchemy import create_engine, URL

engine_url = URL.create(
    "mysql+mysqlconnector",
    username="root",
    password="root",
    host="localhost",
    database="supply_chain_db"
)

engine = create_engine(engine_url)

# STEP 9 - UPLOAD CSV TO SQL

df.to_sql(
    "supply_chain_data",
    con=engine,
    if_exists="replace",
    index=False,
    chunksize=500,
    method="multi"
)

print("Data Uploaded Successfully")

# STEP 10 - TOTAL RECORDS

cursor.execute(
    "SELECT COUNT(*) FROM supply_chain_data"
)

print("\nTotal Records:", cursor.fetchone()[0])

# STEP 11 - DISPLAY DATA

cursor.execute(
    "SELECT * FROM supply_chain_data LIMIT 10"
)

print("\nFirst 10 Records")

for row in cursor.fetchall():
    print(row)

# STEP 12 - TOTAL ORDER QUANTITY

if "OrderQuantity" in df.columns:
    cursor.execute(
        "SELECT SUM(OrderQuantity) FROM supply_chain_data"
    )
    print("\nTotal Order Quantity:", cursor.fetchone()[0])

# STEP 13 - AVERAGE QUANTITY

if "OrderQuantity" in df.columns:
    cursor.execute(
        "SELECT AVG(OrderQuantity) FROM supply_chain_data"
    )
    print("\nAverage Quantity:", cursor.fetchone()[0])

# STEP 14 - REGION ANALYSIS

if "Region" in df.columns:
    cursor.execute("""
        SELECT Region, COUNT(*)
        FROM supply_chain_data
        GROUP BY Region
    """)

    print("\nRegion Analysis")
    for row in cursor.fetchall():
        print(row)

# STEP 15 - CATEGORY ANALYSIS

if "ProductCategory" in df.columns:
    cursor.execute("""
        SELECT ProductCategory, COUNT(*)
        FROM supply_chain_data
        GROUP BY ProductCategory
    """)

    print("\nCategory Analysis")
    for row in cursor.fetchall():
        print(row)

# STEP 16 - WAREHOUSE ANALYSIS

if "Warehouse" in df.columns:
    cursor.execute("""
        SELECT Warehouse, COUNT(*)
        FROM supply_chain_data
        GROUP BY Warehouse
    """)

    print("\nWarehouse Analysis")
    for row in cursor.fetchall():
        print(row)

# STEP 17 - SUPPLIER ANALYSIS

if "SupplierID" in df.columns:
    cursor.execute("""
        SELECT SupplierID, COUNT(*)
        FROM supply_chain_data
        GROUP BY SupplierID
    """)

    print("\nSupplier Analysis")
    for row in cursor.fetchall():
        print(row)

# STEP 18 - STOCK ANALYSIS

if "CurrentStock" in df.columns:
    cursor.execute("""
        SELECT SUM(CurrentStock)
        FROM supply_chain_data
    """)

    print("\nTotal Stock:", cursor.fetchone()[0])

# STEP 19 - RETURN ANALYSIS

if "ReturnFlag" in df.columns:
    cursor.execute("""
        SELECT ReturnFlag, COUNT(*)
        FROM supply_chain_data
        GROUP BY ReturnFlag
    """)

    print("\nReturn Analysis")
    for row in cursor.fetchall():
        print(row)

# STEP 20 - PRICE ANALYSIS

if "UnitPrice" in df.columns:
    cursor.execute("""
        SELECT AVG(UnitPrice), MAX(UnitPrice), MIN(UnitPrice)
        FROM supply_chain_data
    """)

    print("\nPrice Analysis:", cursor.fetchone())

# STEP 21 - COST ANALYSIS

if "UnitCost" in df.columns:
    cursor.execute("""
        SELECT AVG(UnitCost), MAX(UnitCost), MIN(UnitCost)
        FROM supply_chain_data
    """)

    print("\nCost Analysis:", cursor.fetchone())

# STEP 22 - MONTHLY ORDER ANALYSIS

if "OrderDate" in df.columns:
    cursor.execute("""
        SELECT MONTH(OrderDate), COUNT(*)
        FROM supply_chain_data
        GROUP BY MONTH(OrderDate)
        ORDER BY MONTH(OrderDate)
    """)

    print("\nMonthly Orders")
    for row in cursor.fetchall():
        print(row)

# STEP 23 - EXPORT SQL DATA

sql_data = pd.read_sql(
    "SELECT * FROM supply_chain_data",
    engine
)

sql_data.to_csv(
    "supply_chain_sql_export.csv",
    index=False
)

print("\nSQL Export Completed")

# STEP 24 - FINAL OUTPUT

print("\nSQL ANALYSIS COMPLETED")
print("Database: supply_chain_db")
print("Table: supply_chain_data")

cursor.close()
con.close()
engine.dispose()