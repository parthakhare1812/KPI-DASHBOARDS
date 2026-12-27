# Sales Performance & KPI Intelligence Dashboard

**Version:** 1.0  
**Status:** Initial project setup and first deliverables  
**Data:** Synthetic portfolio simulation only  
**Stack:** Python, Pandas, Streamlit, Plotly

## Folder structure
- `data/synthetic_sales_orders.csv` — 12,000 synthetic order records
- `src/generate_data.py` — reproducible dataset generator
- `src/app.py` — initial interactive dashboard application
- `docs/` — charter, business requirements, KPI specification and data dictionary
- `requirements.txt` — Python dependencies

## Run locally
1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Start the dashboard: `streamlit run src/app.py`

## Important
This is a fictional business scenario. All data and patterns are synthetic and must not be represented as actual company performance, real customer activity, or measured business impact. Profit is defined only as net revenue less the simulated product cost; it excludes overheads, taxes, shipping and other expenses.
