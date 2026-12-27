from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Sales KPI Intelligence", page_icon="📈", layout="wide")
st.markdown("""
<style>
.block-container {padding-top: 1.5rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {background: #f6f8fb; border: 1px solid #e7ebf2; padding: 14px 16px; border-radius: 12px;}
div[data-testid="stMetricValue"] {font-size: 1.65rem;}
</style>
""", unsafe_allow_html=True)

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "synthetic_sales_orders.csv"

@st.cache_data
def load_data(path):
    d = pd.read_csv(path, parse_dates=["order_date"])
    d["month"] = d["order_date"].dt.to_period("M").dt.to_timestamp()
    return d

df = load_data(DATA_PATH)
st.title("📈 Sales Performance & KPI Intelligence")
st.caption("Executive analytics dashboard | Fictional retail scenario | Synthetic data only")

with st.sidebar:
    st.header("Explore the data")
    min_d, max_d = df.order_date.min().date(), df.order_date.max().date()
    date_value = st.date_input("Order date range", value=(min_d, max_d), min_value=min_d, max_value=max_d)
    regions = st.multiselect("Region", sorted(df.region.unique()), default=sorted(df.region.unique()))
    cats = st.multiselect("Category", sorted(df.product_category.unique()), default=sorted(df.product_category.unique()))
    channels = st.multiselect("Channel", sorted(df.sales_channel.unique()), default=sorted(df.sales_channel.unique()))
    segments = st.multiselect("Customer segment", sorted(df.customer_segment.unique()), default=sorted(df.customer_segment.unique()))

if isinstance(date_value, tuple) and len(date_value) == 2:
    start, end = pd.Timestamp(date_value[0]), pd.Timestamp(date_value[1])
else:
    start, end = pd.Timestamp(min_d), pd.Timestamp(max_d)

f = df[df.order_date.between(start, end)
       & df.region.isin(regions)
       & df.product_category.isin(cats)
       & df.sales_channel.isin(channels)
       & df.customer_segment.isin(segments)].copy()

if f.empty:
    st.warning("No data matches these filters. Adjust your selections.")
    st.stop()

rev = f.net_revenue_inr.sum()
gross = f.gross_sales_inr.sum()
discount = f.discount_amount_inr.sum()
cost = f.total_cost_inr.sum()
profit = f.profit_inr.sum()
orders = f.order_id.nunique()
units = f.quantity.sum()
margin = profit / rev * 100 if rev else 0
aov = rev / orders if orders else 0
discount_rate = discount / gross * 100 if gross else 0

st.markdown("### Executive overview")
m = st.columns(5)
m[0].metric("Net Revenue", f"₹{rev/100000:.2f} L")
m[1].metric("Recorded Profit*", f"₹{profit/100000:.2f} L")
m[2].metric("Profit Margin*", f"{margin:.1f}%")
m[3].metric("Orders", f"{orders:,}")
m[4].metric("Average Order Value", f"₹{aov:,.0f}")
m2 = st.columns(3)
m2[0].metric("Units Sold", f"{units:,}")
m2[1].metric("Discount Rate", f"{discount_rate:.1f}%")
m2[2].metric("Recorded Product Cost", f"₹{cost/100000:.2f} L")
st.caption(f"Filtered rows: {len(f):,} | Selected period: {start.date()} to {end.date()}")
st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["Executive Overview", "Product & Category", "Discount & Margin", "Data & Definitions"])

with tab1:
    monthly = f.groupby("month", as_index=False).agg(
        Net_Revenue=("net_revenue_inr","sum"), Profit=("profit_inr","sum"))
    monthly["Revenue_Growth_pct"] = monthly.Net_Revenue.pct_change() * 100
    a, b = st.columns([1.5,1])
    with a:
        fig = px.line(monthly, x="month", y="Net_Revenue", markers=True,
                      title="Monthly Net Revenue")
        fig.update_layout(xaxis_title="", yaxis_title="INR", hovermode="x unified")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        ch = f.groupby("sales_channel", as_index=False).agg(Net_Revenue=("net_revenue_inr","sum"))
        fig = px.pie(ch, names="sales_channel", values="Net_Revenue", hole=.58,
                     title="Revenue Mix by Channel")
        st.plotly_chart(fig, use_container_width=True)
    a, b = st.columns(2)
    with a:
        rg = f.groupby("region", as_index=False).agg(Net_Revenue=("net_revenue_inr","sum"))
        fig = px.bar(rg.sort_values("Net_Revenue"), x="Net_Revenue", y="region",
                     orientation="h", title="Regional Revenue Ranking", color="Net_Revenue")
        fig.update_layout(xaxis_title="INR", yaxis_title="")
        st.plotly_chart(fig, use_container_width=True)
    with b:
        cat = f.groupby("product_category", as_index=False).agg(
            Net_Revenue=("net_revenue_inr","sum"), Profit=("profit_inr","sum"))
        fig = px.scatter(cat, x="Net_Revenue", y="Profit", size="Net_Revenue",
                         color="product_category", hover_name="product_category",
                         title="Category Revenue vs Recorded Profit")
        st.plotly_chart(fig, use_container_width=True)
    st.subheader("Monthly performance detail")
    st.dataframe(monthly, use_container_width=True, hide_index=True)

with tab2:
    cat = f.groupby("product_category", as_index=False).agg(
        Net_Revenue=("net_revenue_inr","sum"), Profit=("profit_inr","sum"),
        Units=("quantity","sum"), Orders=("order_id","nunique"))
    cat["Profit_Margin_pct"] = cat.Profit / cat.Net_Revenue.replace(0, pd.NA) * 100
    fig = px.bar(cat.sort_values("Net_Revenue"), x="Net_Revenue", y="product_category",
                 orientation="h", color="Profit_Margin_pct",
                 title="Category Revenue and Recorded-Cost Margin")
    st.plotly_chart(fig, use_container_width=True)
    prod = f.groupby(["product_category","product_name"], as_index=False).agg(
        Net_Revenue=("net_revenue_inr","sum"), Profit=("profit_inr","sum"),
        Units=("quantity","sum"), Orders=("order_id","nunique"))
    prod["Profit_Margin_pct"] = prod.Profit / prod.Net_Revenue.replace(0, pd.NA) * 100
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Top 10 products by net revenue**")
        st.dataframe(prod.nlargest(10,"Net_Revenue"), use_container_width=True, hide_index=True)
    with c2:
        st.markdown("**Bottom 10 products by net revenue**")
        st.dataframe(prod.nsmallest(10,"Net_Revenue"), use_container_width=True, hide_index=True)

with tab3:
    f["discount_band"] = pd.cut(f.discount_pct, bins=[-0.001,.05,.10,.20,.35,1],
                                labels=["0–5%","5–10%","10–20%","20–35%",">35%"])
    db = f.groupby("discount_band", observed=False).agg(
        Net_Revenue=("net_revenue_inr","sum"), Profit=("profit_inr","sum"),
        Orders=("order_id","nunique"), Discount_Rate=("discount_pct","mean")).reset_index()
    db["Profit_Margin_pct"] = db.Profit / db.Net_Revenue.replace(0, pd.NA) * 100
    fig = px.bar(db, x="discount_band", y="Profit_Margin_pct",
                 title="Recorded-Cost Margin by Discount Band", color="Profit_Margin_pct")
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(db, use_container_width=True, hide_index=True)
    st.warning("Differences across discount bands are descriptive only. They do not establish that discounts caused margin changes.")

with tab4:
    st.markdown("**Dataset profile**")
    st.write(f"{len(df):,} synthetic records | {len(df.columns)} fields | {df.order_date.min().date()} to {df.order_date.max().date()}")
    st.markdown("""
    **KPI definitions**
    - Net Revenue = Gross Sales − Discount Amount
    - Recorded Profit = Net Revenue − Recorded Product Cost
    - Profit Margin = Recorded Profit ÷ Net Revenue
    - AOV = Net Revenue ÷ Distinct Orders
    - Discount Rate = Total Discount Amount ÷ Gross Sales

    **Important limitations**
    - All records are synthetic and do not represent a real company or real customers.
    - Profit excludes overhead, tax, shipping, returns and payment fees. It is not operating profit or net income.
    - Generated patterns are not market evidence.
    - Recommendations are hypotheses requiring validation with real business data.
    """)
    st.subheader("Filtered records")
    st.dataframe(f.drop(columns=["month"], errors="ignore"), use_container_width=True, hide_index=True)
    st.download_button("Download filtered data CSV", f.to_csv(index=False).encode("utf-8"),
                       "filtered_sales_data.csv", "text/csv")

st.divider()
st.caption("*Recorded profit and margin are calculated using simulated product costs only. Portfolio simulation — not real business performance.*")
