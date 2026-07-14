-- Purpose: monthly sales/profit trend with month-over-month comparisons.
WITH monthly AS (
 SELECT substr(order_date,1,7) month, SUM(sales) sales, SUM(profit) profit, COUNT(DISTINCT order_id) orders
 FROM retail_orders GROUP BY substr(order_date,1,7)
), compared AS (
 SELECT *, LAG(sales) OVER (ORDER BY month) prior_sales FROM monthly
)
SELECT month, ROUND(sales,2) sales, ROUND(profit,2) profit, orders,
       ROUND(100.0*(sales-prior_sales)/NULLIF(prior_sales,0),2) mom_sales_growth_pct
FROM compared ORDER BY month;
