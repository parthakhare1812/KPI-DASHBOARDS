# Stage 2 — Data Validation & Exploratory Analysis

## Dataset overview
- Records: 12,000
- Columns: 19
- Date coverage: 2024-01-01 to 2025-12-30
- Unique orders: 12,000
- Units sold: 22,821
- Dataset type: **Synthetic portfolio data only**

## Validation results
- Missing columns: 0
- Duplicate order IDs: 0
- Missing values: 0
- Invalid dates: 0
- Calculation mismatches (tolerance ₹0.02): 0
- Non-positive quantity rows: 0
- Negative price/cost rows: 0
- Discount outside 0–100%: 0

### Calculation checks
- net_revenue_equals_gross_less_discount: 0 mismatches
- discount_amount_equals_gross_times_discount_pct: 0 mismatches
- total_cost_equals_quantity_times_unit_cost: 0 mismatches
- profit_equals_net_revenue_less_total_cost: 0 mismatches

## Descriptive KPI snapshot
- Gross Sales: ₹185,138,926.15
- Discounts: ₹13,996,368.57
- Net Revenue: ₹171,142,557.58
- Recorded product cost: ₹124,713,702.39
- Profit (net revenue less recorded product cost): ₹46,428,855.19
- Profit margin on net revenue: 27.13%
- Orders: 12,000
- Average Order Value: ₹14,261.88

## Initial descriptive observations
- Highest net revenue region in this synthetic sample: **South** (₹39,344,126.25).
- Highest net revenue category in this synthetic sample: **Technology** (₹112,068,594.14).
- Highest net revenue channel in this synthetic sample: **Online** (₹79,073,842.36).

These are descriptive observations about generated records, not real-world market findings or causal explanations.

## Interpretation and limitations
- Profit excludes overhead, tax, shipping, returns and payment fees. It is not audited operating profit.
- Generated seasonal and category patterns are simulation assumptions, not evidence of real demand.
- Regional and category differences describe this synthetic sample only.
- Before real business use, reconcile definitions and figures with finance and operational source systems.

## Files
- `validation_results.json`
- `monthly_performance.csv`
- `regional_performance.csv`
- `category_performance.csv`
- `channel_performance.csv`
- `monthly_net_revenue.png`
- `revenue_by_region.png`
- `revenue_by_category.png`
