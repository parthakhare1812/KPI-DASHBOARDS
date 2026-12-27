# KPI Specification — Version 1.0

| KPI | Definition | Calculation | Notes |
|---|---|---|---|
| Gross Sales | Value before discounts | SUM(gross_sales_inr) | INR |
| Discount Amount | Total discount value | SUM(discount_amount_inr) | INR |
| Net Revenue | Sales after discounts | SUM(net_revenue_inr) | INR |
| Total Cost | Recorded product cost | SUM(total_cost_inr) | Excludes overheads, shipping, tax and fees |
| Profit | Net revenue less recorded product cost | SUM(profit_inr) | Contribution-like measure, not audited operating profit |
| Profit Margin | Profit as a share of net revenue | Profit / Net Revenue × 100 | Undefined if net revenue is zero |
| Orders | Number of orders | COUNT DISTINCT(order_id) | One row per order in v1.0 |
| Units Sold | Total quantity | SUM(quantity) | Units |
| Average Order Value (AOV) | Average net revenue per order | Net Revenue / Orders | INR |
| Average Discount Rate | Weighted discount rate | Discount Amount / Gross Sales × 100 | Prefer weighted rate over simple average |
| Revenue Growth | Change in net revenue vs prior comparable period | (Current - Prior) / Prior × 100 | Requires comparable date windows and non-zero prior value |

## Interpretation cautions
- Profit in this dataset is net revenue minus recorded product cost only. It is not net income or audited operating profit.
- Growth comparisons must use like-for-like periods.
- The initial dataset has one row per order; if future versions add multiple order lines, count distinct order IDs.
- All figures are synthetic and should be labelled as such in charts and presentations.
