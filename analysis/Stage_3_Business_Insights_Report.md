# Stage 3 — Business Insights & Dashboard Design

## Purpose
Translate validated synthetic sales records into business questions, decision-oriented visualisations and cautious observations.

## Dataset scope
- 12,000 synthetic order records.
- Date range: 2024-01-01 to 2025-12-30.
- Currency: INR.
- Fictional multi-region retail scenario.

## KPI definitions used
- Net Revenue = Gross Sales − Discount Amount.
- Recorded Product Cost = Quantity × Unit Cost.
- Profit = Net Revenue − Recorded Product Cost.
- Profit Margin = Profit ÷ Net Revenue × 100.
- Orders = distinct order IDs.
- Average Order Value = Net Revenue ÷ distinct orders.
- Monthly Revenue Growth = (Current Month Revenue − Previous Month Revenue) ÷ Previous Month Revenue × 100.

## Descriptive observations from this synthetic dataset
- Highest-revenue region: **South**, with ₹39,344,126 net revenue and 26.9% recorded-cost margin.
- Lowest-margin region: **North**, at 26.6% recorded-cost margin.
- Highest-revenue category: **Technology**, with ₹112,068,594 net revenue.
- Lowest-margin category: **Technology**, at 23.6% recorded-cost margin.
- Highest-revenue channel: **Online**, with ₹79,073,842 net revenue.
- Highest-revenue month: **October 2025**, with ₹8,847,634.
- Lowest-revenue month: **February 2025**, with ₹5,444,161.
- Highest-revenue product: **Laptop** (Technology).
- Lowest-revenue product: **Notebook** (Office Supplies).

These are descriptive outputs of generated data. They are not actual company performance, verified market patterns, or causal explanations.

## Recommended management follow-up questions
1. What explains the margin difference across regions after validating the cost model?
2. Are discounts concentrated in particular products, channels or periods?
3. Are revenue leaders also profit leaders?
4. Are any low-margin products strategically important for basket size or customer retention?
5. Do monthly patterns persist when compared with real, complete, like-for-like periods?

## Dashboard design decisions
- Executive Overview: KPI cards, monthly trend, region and channel contribution.
- Product & Category: category revenue/profit comparison and top/bottom product tables.
- Discount & Margin: discount bands and margin comparison with cautionary interpretation.
- Data & Definitions: dataset profile, KPI formulas, data limitations and download.

## Limitations
The profit measure excludes overheads, taxes, shipping, returns and payment fees. It should not be labelled operating profit or net income. Synthetic generation parameters can create artificial patterns. Recommendations remain hypotheses for further investigation and require validated real-world data and authorized stakeholder review.
