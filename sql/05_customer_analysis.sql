-- Purpose: rank customers and measure cumulative sales concentration.
WITH customers AS (
 SELECT customer_id, customer_name, SUM(sales) sales, SUM(profit) profit FROM retail_orders GROUP BY customer_id, customer_name
), ranked AS (
 SELECT *, SUM(sales) OVER (ORDER BY sales DESC) cumulative_sales, SUM(sales) OVER () total_sales FROM customers
)
SELECT customer_id, customer_name, ROUND(sales,2) sales, ROUND(profit,2) profit,
       ROUND(100.0*cumulative_sales/total_sales,2) cumulative_sales_pct
FROM ranked ORDER BY sales DESC;
