# Sales Performance & KPI Intelligence Dashboard — Portfolio Case Study

> Fictional portfolio simulation using synthetic data; not a real client engagement.

## Business scenario
A hypothetical multi-region retailer wants one consistent view of sales, profitability, discounting, products, regions and channels.

## Scope and role
Self-directed Business Analyst / Analytics Project Builder simulation: requirements, KPI design, data validation, EDA, dashboard development, documentation and automated QA.

## Dataset
- 12,000 order-level records; 18 source fields.
- Date coverage: 2024-01-01 to 2025-12-30.
- INR; reproducible synthetic data generation seed documented in project source.
- No real customer or transaction data.

## KPI definitions
- Gross sales = quantity × unit price.
- Discount amount = gross sales × discount percentage.
- Net revenue = gross sales − discount amount.
- Recorded cost = quantity × unit cost.
- Recorded profit = net revenue − recorded cost.
- Recorded margin = recorded profit ÷ net revenue.
- Average order value = net revenue ÷ order count.

## Synthetic snapshot
| KPI | Value |
|---|---:|
| Orders | 12,000 |
| Net revenue | ₹171,142,558 |
| Recorded profit | ₹46,428,855 |
| Units | 22,821 |
| Average order value | ₹14,262 |
| Recorded margin | 27.1% |

Within the generated dataset, the top revenue groups are South region, Technology category and Online channel. These are synthetic data properties, not market findings.

## Dashboard
Built using Python, Pandas, Streamlit and Plotly. Includes executive overview, product/category analysis, discount/margin analysis, regional intelligence and KPI/data definitions, with filters for date and business dimensions.

## Quality
Stage 2 validation reported no missing values, duplicate order IDs or formula mismatches. Stage 6 automated QA passed 19/19 checks across schema, data quality, KPI formulas, aggregations, filters, empty results and CSV export round-trip. Six UAT scenarios are prepared but pending execution. Browser UI, accessibility, security and performance are not claimed as tested.

## Supporting BA artifacts
Project charter, business requirements, hypothetical stakeholder matrix, KPI dictionary, requirements traceability, AS-IS scenario, TO-BE proposal, root-cause hypotheses, decision brief, QA cases and UAT plan.

## Integrity and limitations
No real client, customers, stakeholder interviews, business approvals, measured savings or actual implementation. City coordinates are approximate. Recorded profit is not operating profit or net income: overheads, tax, shipping, returns and payment fees are excluded. Recommendations are investigation hypotheses only.

## What this demonstrates
A structured workflow from business problem framing through KPI definition, data validation, analysis, dashboarding, communication and quality controls.
