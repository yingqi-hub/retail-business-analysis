-- Purpose: compare regions and states on sales and profitability.
SELECT region, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct,
       COUNT(DISTINCT order_id) orders
FROM retail_orders GROUP BY region ORDER BY sales DESC;
SELECT state, region, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit
FROM retail_orders GROUP BY state, region ORDER BY profit;
