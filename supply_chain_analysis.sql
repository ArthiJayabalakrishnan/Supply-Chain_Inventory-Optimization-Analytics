use supply_chain_db;
show tables;
describe supply_chain_data;
select count(*) as Total_Records from supply_chain_data;
select * from supply_chain_data;
select* from supply_chain_data limit 10;
SELECT
    SUM(OrderID IS NULL) AS Missing_OrderID,
    SUM(OrderDate IS NULL) AS Missing_OrderDate,
    SUM(ProductID IS NULL) AS Missing_ProductID,
    SUM(OrderQuantity IS NULL) AS Missing_Quantity,
    SUM(UnitCost IS NULL) AS Missing_UnitCost,
    SUM(UnitPrice IS NULL) AS Missing_UnitPrice,
    SUM(CurrentStock IS NULL) AS Missing_Stock
FROM supply_chain_data;
SELECT SUM(OrderRevenue) AS Total_Revenue
FROM supply_chain_data;
SELECT SUM(OrderCost) AS Total_Cost
FROM supply_chain_data;
SELECT SUM(GrossProfit) AS Total_Gross_Profit
FROM supply_chain_data;
SELECT
    ProductCategory,
    SUM(OrderQuantity) AS Total_Quantity,
    SUM(OrderRevenue) AS Total_Revenue,
    SUM(GrossProfit) AS Total_Profit
FROM supply_chain_data
GROUP BY ProductCategory
ORDER BY Total_Revenue DESC;
SELECT
    Region,
    SUM(OrderRevenue) AS Total_Revenue,
    SUM(GrossProfit) AS Total_Profit
FROM supply_chain_data
GROUP BY Region
ORDER BY Total_Revenue DESC;
SELECT
    Warehouse,
    SUM(CurrentStock) AS Total_Stock,
    SUM(InventoryValue) AS Total_Inventory_Value
FROM supply_chain_data
GROUP BY Warehouse
ORDER BY Total_Stock DESC;
SELECT
    SalesChannel,
    COUNT(*) AS Total_Orders,
    SUM(OrderRevenue) AS Total_Revenue
FROM supply_chain_data
GROUP BY SalesChannel;
SELECT
    ShippingMode,
    COUNT(*) AS Total_Orders,
    AVG(DeliveryDays) AS Average_Delivery_Days
FROM supply_chain_data
GROUP BY ShippingMode;
SELECT
    OrderStatus,
    COUNT(*) AS Total_Orders
FROM supply_chain_data
GROUP BY OrderStatus;
SELECT
    ProductID,
    ProductCategory,
    Warehouse,
    CurrentStock,
    ReorderPoint
FROM supply_chain_data
WHERE CurrentStock <= ReorderPoint;
SELECT
    ProductCategory,
    SUM(InventoryValue) AS Total_Inventory_Value
FROM supply_chain_data
GROUP BY ProductCategory
ORDER BY Total_Inventory_Value DESC;
SELECT
    YEAR(OrderDate) AS Year,
    MONTH(OrderDate) AS Month,
    SUM(OrderRevenue) AS Monthly_Revenue
FROM supply_chain_data
GROUP BY YEAR(OrderDate), MONTH(OrderDate)
ORDER BY Year, Month;
SELECT
    SupplierID,
    COUNT(*) AS Total_Orders,
    SUM(OrderQuantity) AS Total_Quantity,
    SUM(OrderCost) AS Total_Cost
FROM supply_chain_data
GROUP BY SupplierID
ORDER BY Total_Orders DESC;
SELECT
    ReturnFlag,
    COUNT(*) AS Total_Orders
FROM supply_chain_data
GROUP BY ReturnFlag;
SELECT
    AVG(LeadTimeDays) AS Average_Lead_Time
FROM supply_chain_data;
SELECT
    AVG(DeliveryDays) AS Average_Delivery_Time
FROM supply_chain_data;
SELECT
    COUNT(*) AS Total_Orders,
    SUM(OrderQuantity) AS Total_Quantity,
    SUM(OrderRevenue) AS Total_Revenue,
    SUM(OrderCost) AS Total_Cost,
    SUM(GrossProfit) AS Total_Profit,
    SUM(InventoryValue) AS Total_Inventory_Value,
    AVG(DeliveryDays) AS Average_Delivery_Days
FROM supply_chain_data;
# Select Database
USE supply_chain_db;
# Check Tables
SHOW TABLES;
# Check Table Structure
DESCRIBE supply_chain_data;
#Total Records
SELECT COUNT(*) AS Total_Records
FROM supply_chain_data;
# Display All Records
SELECT *
FROM supply_chain_data;
# Display First 10 Records
SELECT *
FROM supply_chain_data
LIMIT 10;
# Check Missing Values
SELECT
    SUM(OrderID IS NULL) AS Missing_OrderID,
    SUM(OrderDate IS NULL) AS Missing_OrderDate,
    SUM(ProductID IS NULL) AS Missing_ProductID,
    SUM(OrderQuantity IS NULL) AS Missing_Quantity,
    SUM(UnitCost IS NULL) AS Missing_UnitCost,
    SUM(UnitPrice IS NULL) AS Missing_UnitPrice,
    SUM(CurrentStock IS NULL) AS Missing_Stock
FROM supply_chain_data;
# Total Revenue
SELECT SUM(OrderRevenue) AS Total_Revenue
FROM supply_chain_data;
# Total Cost
SELECT SUM(OrderCost) AS Total_Cost
FROM supply_chain_data;
# Total Gross Profit
SELECT SUM(GrossProfit) AS Total_Gross_Profit
FROM supply_chain_data;
# Product Category Analysis
SELECT
    ProductCategory,
    SUM(OrderQuantity) AS Total_Quantity,
    SUM(OrderRevenue) AS Total_Revenue,
    SUM(GrossProfit) AS Total_Profit
FROM supply_chain_data
GROUP BY ProductCategory
ORDER BY Total_Revenue DESC;
# Region-wise Sales Analysis
SELECT
    Region,
    SUM(OrderRevenue) AS Total_Revenue,
    SUM(GrossProfit) AS Total_Profit
FROM supply_chain_data
GROUP BY Region
ORDER BY Total_Revenue DESC;
# Warehouse-wise Inventory
SELECT
    Warehouse,
    SUM(CurrentStock) AS Total_Stock,
    SUM(InventoryValue) AS Total_Inventory_Value
FROM supply_chain_data
GROUP BY Warehouse
ORDER BY Total_Stock DESC;
# Sales Channel Analysis
SELECT
    SalesChannel,
    COUNT(*) AS Total_Orders,
    SUM(OrderRevenue) AS Total_Revenue
FROM supply_chain_data
GROUP BY SalesChannel
ORDER BY Total_Revenue DESC;
# Shipping Mode Analysis
SELECT
    ShippingMode,
    COUNT(*) AS Total_Orders,
    AVG(DeliveryDays) AS Average_Delivery_Days
FROM supply_chain_data
GROUP BY ShippingMode;
# Order Status Analysis
SELECT
    OrderStatus,
    COUNT(*) AS Total_Orders
FROM supply_chain_data
GROUP BY OrderStatus;
# Low Stock Products
SELECT
    ProductID,
    ProductCategory,
    Warehouse,
    CurrentStock,
    ReorderPoint
FROM supply_chain_data
WHERE CurrentStock <= ReorderPoint;
# Stock Shortage Analysis
SELECT
    ProductID,
    CurrentStock,
    ReorderPoint,
    ReorderPoint - CurrentStock AS Stock_Shortage
FROM supply_chain_data
WHERE CurrentStock < ReorderPoint
ORDER BY Stock_Shortage DESC;
# Inventory Value Analysis
SELECT
    ProductCategory,
    SUM(InventoryValue) AS Total_Inventory_Value
FROM supply_chain_data
GROUP BY ProductCategory
ORDER BY Total_Inventory_Value DESC;
# Monthly Revenue Analysis
SELECT
    YEAR(OrderDate) AS Year,
    MONTH(OrderDate) AS Month,
    SUM(OrderRevenue) AS Monthly_Revenue
FROM supply_chain_data
GROUP BY YEAR(OrderDate), MONTH(OrderDate)
ORDER BY Year, Month;
# Supplier-wise Order Analysis
SELECT
    SupplierID,
    COUNT(*) AS Total_Orders,
    SUM(OrderQuantity) AS Total_Quantity,
    SUM(OrderCost) AS Total_Cost
FROM supply_chain_data
GROUP BY SupplierID
ORDER BY Total_Orders DESC;
# Return Analysis
SELECT
    ReturnFlag,
    COUNT(*) AS Total_Orders
FROM supply_chain_data
GROUP BY ReturnFlag;
# Average Lead Time
SELECT
    AVG(LeadTimeDays) AS Average_Lead_Time
FROM supply_chain_data;
# Average Delivery Time
SELECT
    AVG(DeliveryDays) AS Average_Delivery_Time
FROM supply_chain_data;
# Overall Business Performance
SELECT
    COUNT(*) AS Total_Orders,
    SUM(OrderQuantity) AS Total_Quantity,
    SUM(OrderRevenue) AS Total_Revenue,
    SUM(OrderCost) AS Total_Cost,
    SUM(GrossProfit) AS Total_Profit,
    SUM(InventoryValue) AS Total_Inventory_Value,
    AVG(DeliveryDays) AS Average_Delivery_Days
FROM supply_chain_data;