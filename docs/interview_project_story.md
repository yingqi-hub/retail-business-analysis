# Interview Project Story

## 30-second introduction / 30 秒介绍

**中文：** 我用一份包含 9,994 条零售订单明细的数据，从零搭建了 Python、SQL 和 SQLite 的端到端商业分析项目。项目不仅计算销售额、利润率和客单价，也识别了亏损订单、弱势子品类及折扣与利润的关联，并将结果整理为可复现代码、Notebook、图表和业务建议。

**English:** I built an end-to-end retail analysis from 9,994 order lines using Python, SQL, and SQLite. I moved from data-quality validation to KPIs, product, customer, regional, and discount analysis, then translated the evidence into reproducible outputs and commercially testable recommendations.

## Two-minute story

The dataset had 21 fields covering orders, customers, products, geography, sales, discounts, and profit from 2014–2017. I first established data trust: the CSV used CP1252 encoding, but it contained no missing values, duplicate rows, invalid quantities, or negative sales. I standardised fields and dates without deleting data, then built an indexed SQLite table. I designed SQL modules and a Python notebook around the questions a retail decision-maker would ask. The business generated $2.30m sales and $286.4k profit at a 12.47% margin, but 1,022 orders were loss-making. Copiers contributed $55.6k sub-category profit, whereas Tables lost $17.7k. Rows discounted above 40% had a −77.4% aggregate margin, compared with 29.5% at no discount. I treated that as association—not causation—and recommended margin guardrails and controlled validation. The result is a reproducible GitHub project with honest limitations.

## STAR framework

- **Situation:** A raw retail CSV needed to become a credible, recruiter-facing analysis rather than a collection of disconnected charts.
- **Task:** Build a reproducible pipeline and answer only questions supported by the real fields.
- **Action:** Audited quality and encoding, cleaned conservatively, created SQLite/indexes, authored eight SQL modules, built Python analyses and visualisations, reconciled KPIs, and documented limitations.
- **Result:** A validated portfolio covering 5,009 orders, 793 customers, and 1,862 products, with evidence-linked findings and no invented impact claims.

## Most valuable finding / 最有价值发现

**中文：** Tables 有较高销售额但累计亏损 $17,725.48；同时 >40% 折扣明细的总体利润率为 −77.4%。这提示应优先审查该领域的折扣、定价和履约成本，但不能据此直接断言折扣导致亏损。

**English:** Tables combined meaningful revenue with a $17,725.48 aggregate loss, while line items above 40% discount had a −77.4% margin. This prioritises a pricing and cost-to-serve review, but the observational data cannot prove causality.

## Biggest challenge and resolution

The main challenge was distinguishing data errors from economically important negative outcomes. I used explicit validity rules for dates, identifiers, sales, quantity, and discount, retained legitimate loss records, and reported every transformation. This avoided “cleaning away” the business problem.

## Limitations

There are no returns, channels, inventory, unit-cost components, marketing inputs, or experimental controls. Profit cannot be independently reconstructed, customer lifetime cannot be measured, and discount analysis is associative.

## Likely follow-up questions / 追问参考

1. **Why count orders separately from rows? / 为什么区分订单与行？** One order can contain multiple products; using line count would overstate transaction volume. 一个订单包含多条商品明细，因此必须按 `order_id` 去重。
2. **Why not delete outliers? / 为什么不删除异常值？** High sales and negative profit passed business rules and are analytically meaningful. 高销售额或负利润可能是真实业务结果，应保留并分层检查。
3. **Does discount cause losses? / 折扣是否导致亏损？** Not proven. The data shows association and may be confounded by product mix, region, and order characteristics. 只能说明关联，不能证明因果。
4. **What would you add next? / 下一步加什么数据？** Returns, cost components, inventory, campaign exposure, and experiments to estimate contribution margin and causal discount lift.
