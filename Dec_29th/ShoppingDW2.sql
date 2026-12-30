use ShoppingDW
GO

CREATE TABLE DimCategory
(
    CategoryKey INT PRIMARY KEY IDENTITY(1,1),
    CategoryName VARCHAR(50) UNIQUE NOT NULL
);

INSERT INTO DimCategory (CategoryName)
SELECT DISTINCT Category
FROM DimProduct;

ALTER TABLE DimProduct
ADD CategoryKey INT;
GO

UPDATE P
SET P.CategoryKey = C.CategoryKey
FROM DimProduct P
JOIN DimCategory C
    ON P.Category = C.CategoryName;

ALTER TABLE DimProduct
ADD CONSTRAINT FK_Product_Category
FOREIGN KEY (CategoryKey)
REFERENCES DimCategory(CategoryKey);

ALTER TABLE DimProduct
DROP COLUMN Category;
GO

SELECT
    C.CategoryName,
    SUM(F.TotalAmount) AS TotalSales
FROM FactSales F
JOIN DimProduct P
    ON F.ProductKey = P.ProductKey
JOIN DimCategory C
    ON P.CategoryKey = C.CategoryKey
GROUP BY C.CategoryName;

UPDATE ShoppingDB.dbo.Customers
SET city  = 'Delhi'
WHERE CustomerId  =1;



