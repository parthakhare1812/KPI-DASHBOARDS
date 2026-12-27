# Data Dictionary — synthetic_sales_orders.csv

| Field | Type | Description |
|---|---|---|
| order_id | string | Unique synthetic order identifier |
| order_date | date | Order date (YYYY-MM-DD) |
| region | string | Sales region |
| state | string | State/territory associated with the synthetic city |
| city | string | Synthetic order city |
| sales_channel | category | Online, Retail Store or Distributor |
| customer_segment | category | Consumer, Corporate or Small Business |
| product_category | category | Product grouping |
| product_name | string | Product name |
| quantity | integer | Units in the order |
| unit_price_inr | decimal | Unit selling price before discount |
| discount_pct | decimal | Discount fraction, e.g. 0.10 = 10% |
| gross_sales_inr | decimal | Quantity × unit price, with generated seasonal factor |
| discount_amount_inr | decimal | Gross sales × discount percentage |
| net_revenue_inr | decimal | Gross sales − discount amount |
| unit_cost_inr | decimal | Synthetic unit product cost |
| total_cost_inr | decimal | Quantity × unit cost |
| profit_inr | decimal | Net revenue − total cost |

## Data notes
- 12,000 synthetic records generated with NumPy seed 20261227.
- Date coverage: 2024-01-01 through 2025-12-31 (generated date range).
- Currency: Indian Rupees (INR).
- No real customers, transactions or company records are represented.
- The generated seasonal factor is an artificial simulation parameter, not evidence of real seasonal demand.
