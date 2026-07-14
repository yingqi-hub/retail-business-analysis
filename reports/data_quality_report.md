# Data Quality Report

## Scale and structure

The source contains 9,994 rows and 21 columns. `row_id` is unique; 5,009 distinct orders, 793 customers and 1,862 product IDs are present. Order dates span 2014-01-03 to 2017-12-30; ship dates span 2014-01-07 to 2018-01-05.

## Quality findings

- Source encoding is CP1252 rather than UTF-8.
- No missing values, exact duplicate rows, duplicate `row_id` values, negative sales, non-positive quantities, or discounts outside 0–1 were detected.
- Sales range and profit outliers were retained because high values and losses are analytically meaningful and pass business-rule checks.
- There are 1,871 negative-profit line items. These are business outcomes, not automatically data errors.

## Cleaning rules and change log

Columns were converted to snake_case, whitespace was trimmed, dates were parsed using `%m/%d/%Y` and exported as ISO dates, numeric fields were validated, and the processed file was written as UTF-8. No rows were deleted. Raw data was not modified.

## Limitations

No data dictionary or external provenance/licence was supplied. `row_id` is the only confirmed unique line identifier; `order_id`, `customer_id`, and `product_id` are reusable business keys. Postal codes are identifiers, not measures. Returns and channel are absent.
