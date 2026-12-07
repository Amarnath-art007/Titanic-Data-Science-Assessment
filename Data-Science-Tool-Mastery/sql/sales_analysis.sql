
CREATE TABLE sales (
    OrderID INT,
    OrderDate DATE,
    Product VARCHAR(50),
    Category VARCHAR(50),
    Quantity INT,
    UnitPrice DECIMAL(10,2),
    Region VARCHAR(30),
    Salesperson VARCHAR(50)
);

INSERT INTO sales
(OrderID, OrderDate, Product, Category, Quantity, UnitPrice, Region, Salesperson)
VALUES
(1001, '2026-01-05', 'Laptop', 'Electronics', 2, 55000, 'South', 'Ravi'),
(1002, '2026-01-06', 'Mouse', 'Accessories', 5, 500, 'North', 'Anil'),
(1003, '2026-01-07', 'Keyboard', 'Accessories', 3, 1200, 'East', 'Priya'),
(1004, '2026-01-08', 'Monitor', 'Electronics', 2, 12000, 'West', 'Kiran'),
(1005, '2026-01-09', 'Mobile', 'Electronics', 1, 25000, 'South', 'Ravi'),
(1006, '2026-01-10', 'Headphones', 'Accessories', 4, 2000, 'North', 'Anil'),
(1007, '2026-01-11', 'Laptop', 'Electronics', 1, 55000, 'East', 'Priya'),
(1008, '2026-01-12', 'Mouse', 'Accessories', 10, 500, 'West', 'Kiran'),
(1009, '2026-01-13', 'Monitor', 'Electronics', 3, 12000, 'South', 'Ravi'),
(1010, '2026-01-14', 'Keyboard', 'Accessories', 6, 1200, 'North', 'Anil'),
(1011, '2026-01-15', 'Mobile', 'Electronics', 2, 25000, 'East', 'Priya'),
(1012, '2026-01-16', 'Headphones', 'Accessories', 3, 2000, 'West', 'Kiran'),
(1013, '2026-01-17', 'Laptop', 'Electronics', 2, 55000, 'South', 'Ravi'),
(1014, '2026-01-18', 'Mouse', 'Accessories', 8, 500, 'North', 'Anil'),
(1015, '2026-01-19', 'Monitor', 'Electronics', 1, 12000, 'East', 'Priya'),
(1016, '2026-01-20', 'Keyboard', 'Accessories', 4, 1200, 'West', 'Kiran'),
(1017, '2026-01-21', 'Mobile', 'Electronics', 1, 25000, 'South', 'Ravi'),
(1018, '2026-01-22', 'Headphones', 'Accessories', 5, 2000, 'North', 'Anil'),
(1019, '2026-01-23', 'Laptop', 'Electronics', 1, 55000, 'East', 'Priya'),
(1020, '2026-01-24', 'Mouse', 'Accessories', 6, 500, 'West', 'Kiran');
