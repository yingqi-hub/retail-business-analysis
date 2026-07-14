-- Purpose: validate row counts, identifiers, nulls, and numeric constraints.
SELECT COUNT(*) AS line_items, COUNT(DISTINCT row_id) AS unique_row_ids,
       COUNT(DISTINCT order_id) AS orders, SUM(CASE WHEN sales < 0 OR quantity <= 0 OR discount NOT BETWEEN 0 AND 1 THEN 1 ELSE 0 END) AS invalid_rows
FROM retail_orders;
-- Critical-field completeness.
SELECT SUM(CASE WHEN order_id IS NULL THEN 1 ELSE 0 END) AS missing_order_id,
       SUM(CASE WHEN order_date IS NULL THEN 1 ELSE 0 END) AS missing_order_date,
       SUM(CASE WHEN sales IS NULL THEN 1 ELSE 0 END) AS missing_sales,
       SUM(CASE WHEN profit IS NULL THEN 1 ELSE 0 END) AS missing_profit
FROM retail_orders;
