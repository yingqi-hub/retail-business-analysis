# Business Insights

## Executive Summary

The supplied line-item data records 5,009 orders from 2014–2017. Sales reached $2,297,200.86, while 1,022 orders were unprofitable. Profitability varies materially by sub-category and discount level.

## Key Findings

### 1. Overall performance is profitable but leakage is material
**Evidence:** $286,397.02 profit and 12.5% margin; 1,022 loss-making orders. **Impact:** aggregate profit masks transaction-level leakage. **Action:** review negative-profit orders monthly. **Track:** profit margin and loss-making order rate.

### 2. Tables requires a pricing and discount review
**Evidence:** aggregate profit of $-17,725.48 on $206,965.53 sales. **Impact:** revenue from this area dilutes portfolio profit. **Action:** audit product-level discount rules and fulfilment economics. **Track:** sub-category margin and discounted loss rate.

### 3. Deep discounts align with negative profitability
**Evidence:** >40% discount rows had -77.4% margin versus 29.5% at 0%. **Impact:** indiscriminate discounting may destroy value. **Action:** require margin guardrails and test discount thresholds. **Track:** margin by discount band. This dataset supports association, not causal attribution.

### 4. Copiers is the strongest profit pool
**Evidence:** $55,617.82 profit on $149,528.03 sales. **Impact:** its mix and pricing practices may be useful benchmarks. **Action:** protect availability and compare its discount mix with weak categories. **Track:** sales, margin, and stock/service metrics when available.

### 5. Customer and product concentration should be monitored
**Evidence:** 793 customers and 1,862 products are observed; the largest customer generated $25,043.05. **Impact:** concentration can increase volatility. **Action:** track top-10 and top-20 shares quarterly. **Track:** customer/product revenue concentration.

## Limitations

Coverage is 2014-01-03 to 2017-12-30 for orders. The data has no returns flag, channel, unit cost, inventory, acquisition cost, marketing spend, or service-level measures. Profit is supplied rather than reconstructed. Findings are descriptive and do not prove causality or realised business impact.

## Next Steps

Add returns, costs, inventory and campaign data; validate discount guardrails through controlled tests; extend analysis with cohort retention and contribution margin.
