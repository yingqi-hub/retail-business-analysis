-- Purpose: provide an executive performance snapshot at the correct order grain.
WITH orders AS (SELECT order_id, SUM(sales) sales, SUM(profit) profit FROM retail_orders GROUP BY order_id)
SELECT ROUND(SUM(sales),2) AS total_sales, ROUND(SUM(profit),2) AS total_profit,
       ROUND(100.0*SUM(profit)/SUM(sales),2) AS profit_margin_pct,
       COUNT(*) AS total_orders, ROUND(AVG(sales),2) AS average_order_value,
       ROUND(AVG(profit),2) AS average_profit_per_order
FROM orders;
