-- Purpose: rank sub-categories and identify loss-making products.
SELECT sub_category, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct,
       RANK() OVER (ORDER BY SUM(profit) DESC) profit_rank
FROM retail_orders GROUP BY sub_category ORDER BY profit_rank;
-- Product-level loss table uses product_id plus name because names are not guaranteed identifiers.
SELECT product_id, product_name, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit
FROM retail_orders GROUP BY product_id, product_name HAVING SUM(profit)<0 ORDER BY profit;
