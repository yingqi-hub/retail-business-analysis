-- Purpose: surface high-sales products with below-zero aggregate profit for review.
WITH products AS (
 SELECT product_id, product_name, SUM(sales) sales, SUM(profit) profit, AVG(discount) avg_discount
 FROM retail_orders GROUP BY product_id, product_name
), benchmark AS (SELECT AVG(sales) avg_product_sales FROM products)
SELECT product_id, product_name, ROUND(sales,2) sales, ROUND(profit,2) profit, ROUND(100*avg_discount,1) avg_discount_pct
FROM products CROSS JOIN benchmark WHERE sales>avg_product_sales AND profit<0 ORDER BY sales DESC;
