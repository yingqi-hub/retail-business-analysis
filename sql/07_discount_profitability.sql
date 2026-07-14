-- Purpose: compare profitability across mutually exclusive discount bands.
WITH banded AS (
 SELECT CASE WHEN discount=0 THEN '0%' WHEN discount<=.2 THEN '1-20%' WHEN discount<=.4 THEN '21-40%'
             WHEN discount<=.6 THEN '41-60%' ELSE '61-100%' END discount_band,
        CASE WHEN discount=0 THEN 1 WHEN discount<=.2 THEN 2 WHEN discount<=.4 THEN 3 WHEN discount<=.6 THEN 4 ELSE 5 END band_order,
        sales, profit, order_id FROM retail_orders
)
SELECT discount_band, ROUND(SUM(sales),2) sales, ROUND(SUM(profit),2) profit,
       ROUND(100.0*SUM(profit)/NULLIF(SUM(sales),0),2) margin_pct, COUNT(DISTINCT order_id) orders
FROM banded GROUP BY discount_band, band_order ORDER BY band_order;
