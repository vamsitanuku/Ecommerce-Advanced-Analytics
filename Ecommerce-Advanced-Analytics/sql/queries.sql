-- Sales by Category
SELECT Category, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;

-- Profit by Region
SELECT Region, SUM(Profit) AS Total_Profit
FROM sales
GROUP BY Region;

-- Monthly Sales
SELECT DATE_FORMAT(`Order Date`, '%Y-%m') AS Month,
       SUM(Sales) AS Monthly_Sales
FROM sales
GROUP BY Month
ORDER BY Month;

-- Top 5 Products
SELECT `Product Name`, SUM(Sales) AS Total_Sales
FROM sales
GROUP BY `Product Name`
ORDER BY Total_Sales DESC
LIMIT 5;

-- Loss-making products
SELECT `Product Name`, SUM(Profit) AS Total_Profit
FROM sales
GROUP BY `Product Name`
HAVING Total_Profit < 0;