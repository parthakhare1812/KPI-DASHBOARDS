# Stage 3 — Business Insights & Dashboard Enhancement

## New files
- `src/app.py` — enhanced multi-tab dashboard
- `src/app_v1_stage2.py` — preserved earlier dashboard version
- `analysis/monthly_kpi_trends.csv`
- `analysis/product_performance_ranking.csv`
- `analysis/discount_band_analysis.csv`
- `analysis/regional_kpi_analysis.csv`
- `analysis/category_kpi_analysis.csv`
- `analysis/channel_kpi_analysis.csv`
- `analysis/Business_Question_Visual_Map.md`
- `analysis/Stage_3_Business_Insights_Report.md`

## Run
From the project root:
`python -m streamlit run src/app.py`

## Dashboard tabs
1. Executive Overview
2. Product & Category
3. Discount & Margin
4. Data & Definitions

All metrics respond to the sidebar filters.

## Integrity note
The source dataset is synthetic. All observations describe generated records only. Recorded profit excludes overhead, tax, shipping, returns and payment fees. Do not represent results as real company outcomes or causal findings.
