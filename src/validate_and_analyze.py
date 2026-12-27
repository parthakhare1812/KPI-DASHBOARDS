from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic_sales_orders.csv"
OUT = ROOT / "analysis"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
required = [
    "order_id","order_date","region","state","city","sales_channel","customer_segment",
    "product_category","product_name","quantity","unit_price_inr","discount_pct",
    "gross_sales_inr","discount_amount_inr","net_revenue_inr","unit_cost_inr",
    "total_cost_inr","profit_inr"
]
missing_columns = sorted(set(required) - set(df.columns))
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
tol = 0.02
checks = {
    "net_revenue_equals_gross_less_discount": int((np.abs(df["net_revenue_inr"] - (df["gross_sales_inr"] - df["discount_amount_inr"])) > tol).sum()),
    "discount_amount_equals_gross_times_discount_pct": int((np.abs(df["discount_amount_inr"] - (df["gross_sales_inr"] * df["discount_pct"])) > tol).sum()),
    "total_cost_equals_quantity_times_unit_cost": int((np.abs(df["total_cost_inr"] - (df["quantity"] * df["unit_cost_inr"])) > tol).sum()),
    "profit_equals_net_revenue_less_total_cost": int((np.abs(df["profit_inr"] - (df["net_revenue_inr"] - df["total_cost_inr"])) > tol).sum())
}
results = {
    "records": int(len(df)),
    "missing_columns": missing_columns,
    "duplicate_order_ids": int(df["order_id"].duplicated().sum()),
    "missing_values_by_column": {k:int(v) for k,v in df.isna().sum().items()},
    "invalid_dates": int(df["order_date"].isna().sum()),
    "calculation_mismatches": checks,
    "synthetic_data": True
}
(OUT / "validation_results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
df["month"] = df["order_date"].dt.to_period("M").astype(str)
df.groupby("month", as_index=False).agg(
    orders=("order_id","nunique"), net_revenue_inr=("net_revenue_inr","sum"),
    profit_inr=("profit_inr","sum"), units=("quantity","sum")
).to_csv(OUT / "monthly_performance.csv", index=False)
for field, filename in [
    ("region","regional_performance.csv"),
    ("product_category","category_performance.csv"),
    ("sales_channel","channel_performance.csv")
]:
    df.groupby(field, as_index=False).agg(
        orders=("order_id","nunique"), net_revenue_inr=("net_revenue_inr","sum"),
        profit_inr=("profit_inr","sum"), units=("quantity","sum")
    ).to_csv(OUT / filename, index=False)
print("Stage 2 validation and aggregation complete. Review analysis/validation_results.json.")
