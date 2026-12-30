CREATE DATABASE ShoppingDW;
GO

USE ShoppingDW;
GO

CREATE TABLE DimCustomer
(
    CustomerKey INT PRIMARY KEY IDENTITY(1,1),
    CustomerId INT NOT NULL,
    CustomerName VARCHAR(100),
    Email VARCHAR(100),
    City VARCHAR(50)
);

CREATE TABLE DimProduct
(
    ProductKey INT PRIMARY KEY IDENTITY(1,1),
    ProductId INT UNIQUE NOT NULL,
    ProductName VARCHAR(100),
    Category VARCHAR(50),
    Price DECIMAL(10,2)
);

CREATE TABLE DimDate
(
    DateKey INT PRIMARY KEY,
    FullDate DATE UNIQUE NOT NULL,
    DayNumber INT,
    MonthNumber INT,
    MonthName VARCHAR(20),
    QuarterNumber INT,
    YearNumber INT
);

CREATE TABLE FactSales
(
    SalesKey INT PRIMARY KEY IDENTITY(1,1),
    OrderId INT UNIQUE NOT NULL,
    CustomerKey INT NOT NULL,
    ProductKey INT NOT NULL,
    DateKey INT NOT NULL,
    Quantity INT NOT NULL,
    UnitPrice DECIMAL(10,2) NOT NULL,
    TotalAmount DECIMAL(18,2) NOT NULL,

    FOREIGN KEY (CustomerKey)
        REFERENCES DimCustomer(CustomerKey),

    FOREIGN KEY (ProductKey)
        REFERENCES DimProduct(ProductKey),

    FOREIGN KEY (DateKey)
        REFERENCES DimDate(DateKey)
);

INSERT INTO DimCustomer
(
    CustomerId,
    CustomerName,
    Email,
    City
)
SELECT
    CustomerId,
    CustomerName,
    Email,
    City
FROM ShoppingDB.dbo.Customers;

INSERT INTO DimProduct
(
    ProductId,
    ProductName,
    Category,
    Price
)
SELECT
    ProductId,
    ProductName,
    Category,
    Price
FROM ShoppingDB.dbo.Products;

INSERT INTO DimDate
SELECT DISTINCT
    CONVERT(INT, CONVERT(CHAR(8), OrderDate, 112)),
    OrderDate,
    DAY(OrderDate),
    MONTH(OrderDate),
    DATENAME(MONTH, OrderDate),
    DATEPART(QUARTER, OrderDate),
    YEAR(OrderDate)
FROM ShoppingDB.dbo.Orders
WHERE OrderDate IS NOT NULL;

INSERT INTO FactSales
(
    OrderId,
    CustomerKey,
    ProductKey,
    DateKey,
    Quantity,
    UnitPrice,
    TotalAmount
)
SELECT
    O.OrderId,
    C.CustomerKey,
    P.ProductKey,
    D.DateKey,
    O.Quantity,
    P.Price,
    O.Quantity * P.Price
FROM ShoppingDB.dbo.Orders O

INNER JOIN DimCustomer C
    ON O.CustomerId = C.CustomerId

INNER JOIN DimProduct P
    ON O.ProductId = P.ProductId

INNER JOIN DimDate D
    ON O.OrderDate = D.FullDate

WHERE O.OrderStatus <> 'Cancelled';

SELECT
    C.City,
    SUM(F.TotalAmount) AS TotalSales
FROM FactSales F
JOIN DimCustomer C
    ON F.CustomerKey = C.CustomerKey
GROUP BY C.City
ORDER BY TotalSales DESC;

SELECT
    P.Category,
    SUM(F.TotalAmount) AS TotalSales
FROM FactSales F
JOIN DimProduct P
    ON F.ProductKey = P.ProductKey
GROUP BY P.Category;




