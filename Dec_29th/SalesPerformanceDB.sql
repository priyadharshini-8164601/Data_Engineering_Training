CREATE DATABASE SalesPerformanceDB;
GO

USE SalesPerformanceDB;
GO

CREATE TABLE Customers
(
    CustomerId INT IDENTITY(1,1) NOT NULL,
    CustomerName VARCHAR(100) NOT NULL,
    Email VARCHAR(100) NOT NULL,
    City VARCHAR(50) NOT NULL,
    CustomerType VARCHAR(20) NOT NULL
);

CREATE TABLE Products
(
    ProductId INT IDENTITY(1,1) NOT NULL,
    ProductName VARCHAR(100) NOT NULL,
    Category VARCHAR(50) NOT NULL,
    Price DECIMAL(10,2) NOT NULL
);

CREATE TABLE Sales
(
    SaleId INT IDENTITY(1,1) NOT NULL,
    CustomerId INT NOT NULL,
    ProductId INT NOT NULL,
    SaleDate DATETIME NOT NULL,
    Quantity INT NOT NULL,
    UnitPrice DECIMAL(10,2) NOT NULL,
    TotalAmount DECIMAL(12,2) NOT NULL,
    PaymentMode VARCHAR(30) NOT NULL,
    OrderStatus VARCHAR(30) NOT NULL
);

;WITH Numbers AS
(
    SELECT TOP (100000)
        ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS Num
    FROM sys.all_objects A
    CROSS JOIN sys.all_objects B
)
INSERT INTO Customers
(
    CustomerName,
    Email,
    City,
    CustomerType
)
SELECT
    CONCAT('Customer ', Num),
    CONCAT('customer', Num, '@example.com'),

    CASE Num % 6
        WHEN 0 THEN 'Hyderabad'
        WHEN 1 THEN 'Bangalore'
        WHEN 2 THEN 'Chennai'
        WHEN 3 THEN 'Mumbai'
        WHEN 4 THEN 'Delhi'
        ELSE 'Pune'
    END,

    CASE
        WHEN Num % 10 = 0 THEN 'Premium'
        ELSE 'Regular'
    END

FROM Numbers;

;WITH Numbers AS
(
    SELECT TOP (1000)
        ROW_NUMBER() OVER (ORDER BY (SELECT NULL)) AS Num
    FROM sys.all_objects A
    CROSS JOIN sys.all_objects B
)
INSERT INTO Products
(
    ProductName,
    Category,
    Price
)
SELECT
    CONCAT('Product ', Num),

    CASE Num % 5
        WHEN 0 THEN 'Electronics'
        WHEN 1 THEN 'Furniture'
        WHEN 2 THEN 'Clothing'
        WHEN 3 THEN 'Accessories'
        ELSE 'Appliances'
    END,

    100 + (Num * 25)

FROM Numbers;

CREATE TABLE #SalesData
(
    CustomerId INT,
    ProductId INT,
    SaleDate DATETIME,
    Quantity INT,
    PaymentMode VARCHAR(30),
    OrderStatus VARCHAR(30)
);

INSERT INTO #SalesData
SELECT TOP (1000000)

    ABS(CAST(CHECKSUM(NEWID()) AS BIGINT)) % 100000 + 1,

    ABS(CAST(CHECKSUM(NEWID()) AS BIGINT)) % 1000 + 1,

    DATEADD
    (
        SECOND,
        ABS(CAST(CHECKSUM(NEWID()) AS BIGINT)) % 94694400,
        CAST('20240101' AS DATETIME)
    ),

    ABS(CAST(CHECKSUM(NEWID()) AS BIGINT)) % 10 + 1,

    CASE ABS(CAST(CHECKSUM(NEWID()) AS BIGINT)) % 4
        WHEN 0 THEN 'UPI'
        WHEN 1 THEN 'Credit Card'
        WHEN 2 THEN 'Debit Card'
        ELSE 'Cash'
    END,

    CASE ABS(CAST(CHECKSUM(NEWID()) AS BIGINT)) % 10
        WHEN 0 THEN 'Cancelled'
        WHEN 1 THEN 'Pending'
        ELSE 'Delivered'
    END

FROM sys.all_objects A
CROSS JOIN sys.all_objects B
CROSS JOIN sys.all_objects C;

INSERT INTO Sales
(
    CustomerId,
    ProductId,
    SaleDate,
    Quantity,
    UnitPrice,
    TotalAmount,
    PaymentMode,
    OrderStatus
)
SELECT
    S.CustomerId,
    S.ProductId,
    S.SaleDate,
    S.Quantity,
    P.Price,
    S.Quantity * P.Price,
    S.PaymentMode,
    S.OrderStatus
FROM #SalesData S
INNER JOIN Products P
    ON S.ProductId = P.ProductId;

DROP TABLE #SalesData;

SELECT COUNT(*) AS TotalSales FROM CUSTOMERS;

SELECT COUNT(*) AS TotalProducts FROM Products;

SELECT COUNT(*) AS TotalSales FROM Sales;

SELECT
    OBJECT_NAME(object_id) AS TableName,
    name AS IndexName,
    type_desc AS IndexType
FROM sys.indexes
WHERE object_id IN
(
    OBJECT_ID('Customers'),
    OBJECT_ID('Products'),
    OBJECT_ID('Sales')
);

SELECT * INTO #TestSales FROM Sales;

SET STATISTICS PROFILE ON;

SELECT * 
FROM Sales 
WHERE SaleID = 500000;

SET STATISTICS PROFILE OFF;

CREATE CLUSTERED INDEX IX_SaleId
ON #TestSales(SaleId);

SET STATISTICS PROFILE ON;

SELECT *
FROM #TestSales WITH (FORCESCAN)
WHERE SaleId = 500000;

SET STATISTICS PROFILE OFF;

SELECT *
FROM #TestSales WITH (FORCESEEk)
WHERE SaleId = 500000;

SET STATISTICS IO ON;
SET STATISTICS TIME ON;

SELECT * 
FROM Sales
WHERE SaleId = 500000;

CREATE NONCLUSTERED INDEX IX_Sales_SaleId_Seek
ON Sales(SaleId);

SET STATISTICS IO ON;
SET STATISTICS TIME ON;

SELECT * 
FROM Sales WITH (FORCESCAN)
WHERE SaleId = 500000;

SELECT * 
FROM Sales WITH (FORCESEEK)
WHERE SaleId = 500000;

WITH HighValueSales AS
(
  SELECT SaleId,CustomerId,TotalAmount
  FROM Sales
  WHERE TotalAmount > 100000
)

SELECT * FROM HighValueSales;

SET STATISTICS PROFILE OFF;
SET STATISTICS IO OFF;
SET STATISTICS TIME OFF;

WITH CustomerSales AS
(
    SELECT
        CustomerId,
        SUM(TotalAmount) AS TotalPurchase
    FROM Sales
    GROUP BY CustomerId
)

SELECT *
FROM CustomerSales
WHERE TotalPurchase > 500000; -- CTE with Aggregation

WITH CustomerSales AS
(
    SELECT
        CustomerId,
        SUM(TotalAmount) AS TotalPurchase
    FROM Sales
    GROUP BY CustomerId
)

SELECT
    C.CustomerName,
    C.City,
    CS.TotalPurchase
FROM CustomerSales CS
JOIN Customers C
    ON CS.CustomerId = C.CustomerId
WHERE CS.TotalPurchase > 500000;

WITH CustomerSales AS
(
    SELECT
        CustomerId,
        SUM(TotalAmount) AS TotalPurchase
    FROM Sales
    GROUP BY CustomerId
),
PremiumCustomers AS
(
    SELECT *
    FROM Customers
    WHERE CustomerType = 'Premium'
)

SELECT
    P.CustomerName,
    C.TotalPurchase
FROM PremiumCustomers P
JOIN CustomerSales C
    ON P.CustomerId = C.CustomerId;

SELECT
    CustomerId,
    SUM(TotalAmount) AS TotalPurchase
FROM Sales
GROUP BY CustomerId

SELECT
    SaleId,
    CustomerId,
    TotalAmount,
    SUM(TotalAmount) OVER
    (
        PARTITION BY CustomerId
    ) AS TotalPurchase
FROM Sales
WHERE CustomerId IN (101, 102);

SELECT TOP 10
    SaleId,
    TotalAmount,
    ROW_NUMBER() OVER
    (
        ORDER BY TotalAmount DESC, SaleId
    ) AS RowNum
FROM Sales
ORDER BY RowNum;

WITH EmployeeSalary AS
(
    SELECT * FROM
    (VALUES
        ('Rahul', 90000),
        ('Ahmed', 85000),
        ('Priya', 85000),
        ('Sneha', 80000),
        ('Arjun', 75000),
        ('Kiran', 75000),
        ('Divya', 75000),
        ('Rohan', 70000)
    ) AS E(EmployeeName, Salary)
)
SELECT
    EmployeeName,
    Salary,

    ROW_NUMBER() OVER
    (ORDER BY Salary DESC, EmployeeName) AS RowNum,

    RANK() OVER
    (ORDER BY Salary DESC) AS RankNum,

    DENSE_RANK() OVER
    (ORDER BY Salary DESC) AS DenseRankNum

FROM EmployeeSalary
ORDER BY RowNum;

