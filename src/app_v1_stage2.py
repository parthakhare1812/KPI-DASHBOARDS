from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Sales KPI Dashboard", page_icon="📊", layout="wide")
st.title("📊 Sales Performance & KPI Intelligence")
st.caption("Portfolio simulation • Synthetic data only • Currency: INR")

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "synthetic_sales_orders.csv"

@st.cache_data
def load_data(path):
    data = pd.read_csv(path, parse_dates=["order_date"])
    return data

df = load_data(DATA_PATH)

with st.sidebar:
    st.header("Dashboard filters")
    min_date, max_date = df["order_date"].min().date(), df["order_date"].max().date()
    date_range = st.date_input("Order date range", value=(min_date, max_date),
                               min_value=min_date, max_value=max_date)
    regions = st.multiselect("Region", sorted(df["region"].unique()), default=sorted(df["region"].unique()))
    categories = st.multiselect("Product category", sorted(df["product_category"].unique()),
                                default=sorted(df["product_category"].unique()))
    channels = st.multiselect("Sales channel", sorted(df["sales_channel"].unique()),
                              default=sorted(df["sales_channel"].unique()))
    segments = st.multiselect("Customer segment", sorted(df["customer_segment"].unique()),
                              default=sorted(df["customer_segment"].unique()))

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
else:
    start_date, end_date = df["order_date"].min(), df["order_date"].max()

f = df[
    df["order_date"].between(start_date, end_date)
    & df["region"].isin(regions)
    & df["product_category"].isin(categories)
    & df["sales_channel"].isin(channels)
    & df["customer_segment"].isin(segments)
].copy()

if f.empty:
    st.warning("No records match the selected filters. Adjust the filters to continue.")
    st.stop()

revenue = f["net_revenue_inr"].sum()
profit = f["profit_inr"].sum()
gross = f["gross_sales_inr"].sum()
orders = f["order_id"].nunique()
units = f["quantity"].sum()
margin = (profit / revenue * 100) if revenue else 0
aov = revenue / orders if orders else 0
discount_rate = (f["discount_amount_inr"].sum() / gross * 100) if gross else 0

kpis = [
    ("Net Revenue", f"₹{revenue:,.0f}"),
    ("Profit*", f"₹{profit:,.0f}"),
    ("Profit Margin*", f"{margin:.1f}%"),
    ("Orders", f"{orders:,}"),
    ("Units Sold", f"{units:,}"),
    ("Average Order Value", f"₹{aov:,.0f}"),
]
cols = st.columns(len(kpis))
for col, (label, value) in zip(cols, kpis):
    col.metric(label, value)

st.caption(f"Filtered records: {len(f):,} | Weighted discount rate: {discount_rate:.1f}%")
st.divider()

monthly = (f.set_index("order_date").resample("MS")
           .agg(Net_Revenue=("net_revenue_inr", "sum"),
                Profit=("profit_inr", "sum")).reset_index())
left, right = st.columns(2)
with left:
    fig = px.line(monthly, x="order_date", y="Net_Revenue", markers=True,
                  title="Monthly Net Revenue Trend")
    fig.update_layout(xaxis_title="", yaxis_title="INR")
    st.plotly_chart(fig, use_container_width=True)
with right:
    region_data = f.groupby("region", as_index=False).agg(
        Net_Revenue=("net_revenue_inr", "sum"), Profit=("profit_inr", "sum"))
    fig = px.bar(region_data, x="region", y="Net_Revenue", color="region",
                 title="Net Revenue by Region")
    fig.update_layout(showlegend=False, xaxis_title="", yaxis_title="INR")
    st.plotly_chart(fig, use_container_width=True)

left, right = st.columns(2)
with left:
    cat_data = f.groupby("product_category", as_index=False).agg(
        Net_Revenue=("net_revenue_inr", "sum"), Profit=("profit_inr", "sum"))
    fig = px.bar(cat_data.sort_values("Net_Revenue", ascending=True),
                 x="Net_Revenue", y="product_category", orientation="h",
                 title="Net Revenue by Product Category")
    fig.update_layout(xaxis_title="INR", yaxis_title="")
    st.plotly_chart(fig, use_container_width=True)
with right:
    channel_data = f.groupby("sales_channel", as_index=False).agg(
        Net_Revenue=("net_revenue_inr", "sum"), Orders=("order_id", "nunique"))
    fig = px.pie(channel_data, names="sales_channel", values="Net_Revenue",
                 title="Revenue Mix by Sales Channel", hole=0.55)
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Product performance")
product_data = f.groupby(["product_category", "product_name"], as_index=False).agg(
    Orders=("order_id", "nunique"), Units=("quantity", "sum"),
    Net_Revenue=("net_revenue_inr", "sum"), Profit=("profit_inr", "sum"))
product_data["Profit_Margin_pct"] = (
    product_data["Profit"] / product_data["Net_Revenue"].replace(0, pd.NA) * 100
).round(1)
st.dataframe(product_data.sort_values("Net_Revenue", ascending=False), use_container_width=True)

st.download_button("Download filtered records (CSV)", f.to_csv(index=False).encode("utf-8"),
                   file_name="filtered_sales_records.csv", mime="text/csv")

with st.expander("KPI definitions and limitations"):
    st.markdown("""
    - **Net Revenue:** gross sales less discounts.
    - **Profit*:** net revenue less simulated product cost only.
    - **Profit Margin*:** profit divided by net revenue.
    - **Average Order Value:** net revenue divided by distinct orders.
    - **Weighted Discount Rate:** total discount amount divided by gross sales.

    *Profit and margin are not audited operating profit or net margin. Overheads,
    tax, shipping, returns and payment fees are not included. All data is synthetic.
    """)
st.info("This dashboard uses synthetic portfolio data. Its trends and findings are not real-world business evidence.")
