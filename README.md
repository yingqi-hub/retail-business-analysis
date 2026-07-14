# Retail Business Analysis

An end-to-end retail analytics portfolio project using Python, SQL, and SQLite to turn 9,994 order-line records into reproducible performance analysis, evidence-based commercial insights, and recruiter-ready deliverables.

![Monthly sales trend](images/monthly_sales_trend.png)

## Project Overview

The project evaluates sales performance, profitability, product and customer contribution, regional mix, and discount-related risk in the supplied US retail dataset. It demonstrates a complete workflow: raw-data audit, conservative cleaning, relational storage, tested SQL, Python analysis, visualisation, and business communication.

## Business Problem and Objectives

Management-style questions include: How did sales and profit change over time? Which categories, products, customers, and regions contribute most? Where do high sales coexist with weak profit? How does observed profitability differ by discount band? The goal is to prioritise areas for further commercial investigation without claiming causal or realised impact.

## Dataset

The supplied `Sample - Superstore.csv` contains 9,994 line items and 21 columns, covering order dates from 3 January 2014 to 30 December 2017. It includes orders, customers, products, geography, sales, quantity, discount, and profit. No publisher, licence, or data dictionary was provided, so external provenance is not inferred. See [data documentation](data/README.md).

## Tools and Technologies

Python (pandas, NumPy, Matplotlib), SQLite, SQL window functions, and Jupyter Notebook.

## Repository Structure

```text
data/         raw source, processed analytical CSV, documentation
database/     reproducible SQLite database
docs/         business questions and job-search materials
images/       README-ready analytical charts
notebooks/    executed business analysis notebook
reports/      data quality, KPIs, findings, insights, validation
sql/          tested analytical SQL modules
src/          cleaning, database, and output-generation scripts
```

## Analytical Workflow

1. Validate encoding, schema, dates, nulls, duplicates, identifiers, and numeric rules.
2. Standardise columns/dates without deleting valid records; export UTF-8 processed data.
3. Rebuild SQLite with analytical indexes.
4. Run SQL and Python analyses at line, order, product, customer, and geographic grains.
5. Reconcile KPIs, generate charts, and document limitations and actions.

## Key KPIs

| KPI | Result |
|---|---:|
| Sales | $2,297,200.86 |
| Profit | $286,397.02 |
| Profit margin | 12.47% |
| Orders | 5,009 |
| Average order value | $458.61 |
| Customers / products | 793 / 1,862 |
| Loss-making orders | 1,022 |

## Key Findings and Recommendations

- Copiers generated the highest sub-category profit ($55,617.82), while Tables generated a $17,725.48 loss. Review Table-level pricing, discount rules, and cost-to-serve; benchmark stronger Copiers economics.
- Line items discounted above 40% produced a −77.4% aggregate margin versus 29.5% for zero-discount rows. Introduce margin guardrails and validate thresholds experimentally; this relationship is descriptive, not causal.
- Technology led categories by sales and West led regions. Monitor regional and category margin alongside sales to prevent mix-driven profit dilution.
- 1,022 orders and 306 products were loss-making in aggregate. Establish a monthly exception review and track loss-making order rate.

Detailed evidence and caveats: [business insights](reports/business_insights.md).

## Visualisation Preview

![Category performance](images/category_performance.png)
![Discount profitability](images/discount_profitability.png)
![Regional performance](images/regional_performance.png)

## How to Run

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/data_cleaning.py
python src/build_database.py
python src/run_analysis.py
```

The final command regenerates the reports and charts, then executes and saves the Notebook in sequence. All project code resolves paths from the repository root and does not depend on the original local source path.

## Data Limitations and Future Improvements

The dataset lacks returns, channel, cost components, inventory, marketing, acquisition cost, and service-level data. Profit is supplied, not reconstructed. Findings are descriptive and cannot establish causality. Future work should add these sources, validate discount policies with controlled tests, and extend customer analysis with cohort/retention data.

## Author

Prepared as an independent retail analytics portfolio project. Author identity and professional contact details are intentionally omitted from this repository copy.
