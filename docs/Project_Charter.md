# Project Charter — Sales Performance & KPI Intelligence Dashboard

## 1. Project overview
A fictional multi-region retail company needs a consolidated view of sales performance. This portfolio simulation will define business questions, prepare a synthetic order-level dataset, specify KPIs, and build an interactive dashboard using Python, Streamlit and Plotly.

## 2. Business problem
Sales information is assumed to be spread across operational reports, making it difficult for decision-makers to compare revenue, profitability, product performance, channels and regions consistently. This is a scenario assumption for the simulation, not a verified claim about a real company.

## 3. Objectives
- Provide an executive overview of sales and profitability.
- Analyze monthly and quarterly trends.
- Compare regions, channels, customer segments and product categories.
- Identify high-revenue and low-profit areas for further investigation.
- Make KPI definitions and calculation logic transparent.

## 4. Scope
**In scope:** synthetic order-level data, data quality checks, KPI definitions, exploratory analysis, interactive dashboard, insight narrative, recommendations, presentation and portfolio documentation.

**Out of scope:** real customer data, connection to a live ERP/CRM, actual company performance claims, forecasting presented as fact, production deployment, and claims of realized business impact.

## 5. Stakeholders (scenario roles)
- Sales Director — executive performance overview.
- Regional Sales Manager — regional and city comparisons.
- Category Manager — product/category performance.
- Finance Analyst — revenue, cost, discount and profit consistency.
- Business Analyst — requirements, KPI definitions, analysis and communication.

## 6. Success criteria
- Dataset contains documented fields and reproducible generation logic.
- KPI calculations are defined and testable.
- Dashboard supports date and category/region/channel filters.
- Charts and metrics reconcile to the underlying dataset.
- Insights distinguish observed synthetic-data patterns from hypotheses.
- Limitations and simulation status are visible in the final portfolio.

## 7. Assumptions and constraints
- All records are synthetic and generated for learning/portfolio demonstration.
- Currency is INR.
- Each row represents one order line and each order ID is unique in this initial dataset.
- Cost is represented as unit cost multiplied by quantity.
- Returns, taxes, shipping costs, payment fees and inventory are not modelled in v1.0.
- The dataset's generated patterns must not be represented as real market evidence.

## 8. Risks
- Misinterpretation of simulated patterns as real business findings.
- KPI ambiguity (gross sales vs net revenue vs profit).
- Missing cost components may overstate or understate profitability.
- Small subgroup sizes may make comparisons unstable.
- Date and filter logic errors could distort dashboard outputs.

## 9. Governance
The project author acts as Business Analyst and dashboard developer in this simulation. Recommendations are analytical proposals, not approved business decisions. Any real-world decision would require validated company data and authorized stakeholder review.
