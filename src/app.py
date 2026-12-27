from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Sales KPI Intelligence | Executive", page_icon="📊", layout="wide")
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "synthetic_sales_orders.csv"

# Executive visual system
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&display=swap');
html, body, [class*="css"] {font-family: 'DM Sans', sans-serif;}
.block-container {padding-top: 1.2rem; padding-bottom: 2.4rem; max-width: 1500px;}
[data-testid="stMetric"] {background: linear-gradient(135deg,#101c35,#1b3157); border: 1px solid #2c4268;
padding: 15px 17px; border-radius: 13px; color: #fff;}
[data-testid="stMetricLabel"] {color:#d3def0 !important;}
[data-testid="stMetricValue"] {color:#ffffff !important; font-weight:700;}
[data-testid="stMetricDelta"] {font-size:0.82rem;}
section[data-testid="stSidebar"] {background:#f4f7fb;}
h1 {letter-spacing:-0.04em;}
div[data-testid="stTabs"] button {font-weight:600;}
.small-note {color:#6b7280;font-size:0.82rem;}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data(path):
    d = pd.read_csv(path, parse_dates=["order_date"])
    d["month"] = d["order_date"].dt.to_period("M").dt.to_timestamp()
    return d

df = load_data(DATA_PATH)
st.title("Sales Performance & KPI Intelligence")
st.markdown("**Executive decision dashboard**  ·  Fictional retail scenario  ·  Synthetic data only")

with st.sidebar:
    st.markdown("## Dashboard controls")
    min_d, max_d = df.order_date.min().date(), df.order_date.max().date()
    date_range = st.date_input("Analysis period", value=(min_d,max_d), min_value=min_d, max_value=max_d)
    region_options = sorted(df.region.unique())
    category_options = sorted(df.product_category.unique())
    channel_options = sorted(df.sales_channel.unique())
    segment_options = sorted(df.customer_segment.unique())
    regions = st.multiselect("Region", region_options, default=region_options)
    categories = st.multiselect("Product category", category_options, default=category_options)
    channels = st.multiselect("Sales channel", channel_options, default=channel_options)
    segments = st.multiselect("Customer segment", segment_options, default=segment_options)
    st.markdown("---")
    st.caption("All data is generated for portfolio demonstration. No real customer or company data is used.")

if isinstance(date_range, tuple) and len(date_range)==2:
    start, end = pd.Timestamp(date_range[0]), pd.Timestamp(date_range[1])
else:
    start, end = pd.Timestamp(min_d), pd.Timestamp(max_d)

current = df[df.order_date.between(start,end) & df.region.isin(regions) &
             df.product_category.isin(categories) & df.sales_channel.isin(channels) &
             df.customer_segment.isin(segments)].copy()

if current.empty:
    st.warning("No records match the selected filters. Adjust the filters.")
    st.stop()

# Prior-period comparison: same duration immediately before selected period, same non-date filters.
duration = (end - start) + pd.Timedelta(days=1)
prior_start = start - duration
prior_end = start - pd.Timedelta(days=1)
prior = df[df.order_date.between(prior_start,prior_end) & df.region.isin(regions) &
           df.product_category.isin(categories) & df.sales_channel.isin(channels) &
           df.customer_segment.isin(segments)].copy()

def metrics(data):
    revenue = data.net_revenue_inr.sum()
    profit = data.profit_inr.sum()
    orders = data.order_id.nunique()
    units = data.quantity.sum()
    margin = profit/revenue*100 if revenue else 0
    aov = revenue/orders if orders else 0
    return {"revenue":revenue,"profit":profit,"orders":orders,"units":units,"margin":margin,"aov":aov}

cur, prev = metrics(current), metrics(prior)
def delta_pct(now, before):
    if before == 0:
        return None
    return (now-before)/abs(before)*100

def delta_label(now,before):
    d = delta_pct(now,before)
    if d is None:
        return "No comparable prior-period data"
    return f"{d:+.1f}% vs prior period"

st.markdown("### Executive performance snapshot")
st.caption(f"Selected period: {start:%d %b %Y} – {end:%d %b %Y}  |  {len(current):,} filtered records")
k = st.columns(5)
k[0].metric("Net Revenue", f"₹{cur['revenue']/100000:.2f}L", delta_label(cur["revenue"],prev["revenue"]))
k[1].metric("Recorded Profit*", f"₹{cur['profit']/100000:.2f}L", delta_label(cur["profit"],prev["profit"]))
k[2].metric("Profit Margin*", f"{cur['margin']:.1f}%", f"{cur['margin']-prev['margin']:+.1f} pp" if prev["revenue"] else None)
k[3].metric("Orders", f"{cur['orders']:,}", delta_label(cur["orders"],prev["orders"]))
k[4].metric("Average Order Value", f"₹{cur['aov']:,.0f}", delta_label(cur["aov"],prev["aov"]))

# Navigation tabs
overview, geography, product_tab, recommendations, definitions = st.tabs([
    "Executive Overview","Regional Intelligence","Product Profitability","Business Actions","Data & KPI Notes"
])

with overview:
    left,right = st.columns([1.6,1])
    monthly = current.groupby("month",as_index=False).agg(
        Net_Revenue=("net_revenue_inr","sum"), Recorded_Profit=("profit_inr","sum"))
    with left:
        fig = px.line(monthly,x="month",y="Net_Revenue",markers=True,
                      title="Revenue trajectory",template="plotly_white")
        fig.update_traces(line=dict(width=3),marker=dict(size=7))
        fig.update_layout(margin=dict(l=10,r=10,t=55,b=10),xaxis_title="",yaxis_title="Net revenue (INR)")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        mix = current.groupby("sales_channel",as_index=False).net_revenue_inr.sum()
        fig = px.pie(mix,names="sales_channel",values="net_revenue_inr",hole=.62,
                     title="Revenue mix by channel",template="plotly_white")
        fig.update_layout(margin=dict(l=10,r=10,t=55,b=10),legend_title="")
        st.plotly_chart(fig,use_container_width=True)
    a,b = st.columns(2)
    with a:
        reg = current.groupby("region",as_index=False).net_revenue_inr.sum().sort_values("net_revenue_inr")
        fig = px.bar(reg,x="net_revenue_inr",y="region",orientation="h",color="net_revenue_inr",
                     title="Regional revenue ranking",template="plotly_white",color_continuous_scale="Blues")
        fig.update_layout(coloraxis_showscale=False,margin=dict(l=10,r=10,t=55,b=10),xaxis_title="INR",yaxis_title="")
        st.plotly_chart(fig,use_container_width=True)
    with b:
        cat = current.groupby("product_category",as_index=False).agg(
            Revenue=("net_revenue_inr","sum"),Profit=("profit_inr","sum"))
        cat["Margin"] = cat.Profit/cat.Revenue*100
        fig = px.scatter(cat,x="Revenue",y="Margin",size="Revenue",color="product_category",
                         hover_name="product_category",title="Category scale vs recorded-cost margin",
                         template="plotly_white")
        fig.update_layout(margin=dict(l=10,r=10,t=55,b=10),xaxis_title="Net revenue (INR)",yaxis_title="Margin (%)")
        st.plotly_chart(fig,use_container_width=True)
    st.caption("Prior-period comparisons use the immediately preceding date window of equal length. If that window has no data, no percentage comparison is shown.")

with geography:
    st.markdown("### Regional performance")
    st.caption("City coordinates are approximate display locations for the fictional scenario; markers represent aggregated synthetic revenue.")
    city_coords = {
        "Delhi":(28.6139,77.2090),"Jaipur":(26.9124,75.7873),"Chandigarh":(30.7333,76.7794),"Lucknow":(26.8467,80.9462),
        "Bengaluru":(12.9716,77.5946),"Chennai":(13.0827,80.2707),"Hyderabad":(17.3850,78.4867),"Kochi":(9.9312,76.2673),
        "Kolkata":(22.5726,88.3639),"Bhubaneswar":(20.2961,85.8245),"Guwahati":(26.1445,91.7362),"Patna":(25.5941,85.1376),
        "Mumbai":(19.0760,72.8777),"Pune":(18.5204,73.8567),"Ahmedabad":(23.0225,72.5714),"Surat":(21.1702,72.8311),
        "Bhopal":(23.2599,77.4126),"Indore":(22.7196,75.8577),"Nagpur":(21.1458,79.0882),"Raipur":(21.2514,81.6296)
    }
    city = current.groupby(["city","region"],as_index=False).agg(
        Revenue=("net_revenue_inr","sum"),Profit=("profit_inr","sum"),Orders=("order_id","nunique"))
    city["lat"] = city.city.map(lambda x:city_coords.get(x,(None,None))[0])
    city["lon"] = city.city.map(lambda x:city_coords.get(x,(None,None))[1])
    city = city.dropna(subset=["lat","lon"])
    fig = px.scatter_geo(city,lat="lat",lon="lon",size="Revenue",color="region",
                         hover_name="city",hover_data={"Revenue":":,.0f","Profit":":,.0f","Orders":True,"lat":False,"lon":False},
                         scope="asia",projection="natural earth",title="Synthetic revenue distribution by city",
                         template="plotly_white")
    fig.update_geos(fitbounds="locations",visible=True, showcountries=True, countrycolor="#cbd5e1")
    fig.update_layout(height=540,margin=dict(l=5,r=5,t=55,b=5))
    st.plotly_chart(fig,use_container_width=True)
    reg = current.groupby("region",as_index=False).agg(
        Revenue=("net_revenue_inr","sum"),Profit=("profit_inr","sum"),Orders=("order_id","nunique"),Units=("quantity","sum"))
    reg["Recorded_Margin_pct"] = reg.Profit/reg.Revenue*100
    reg["Revenue_Share_pct"] = reg.Revenue/reg.Revenue.sum()*100
    st.dataframe(reg.sort_values("Revenue",ascending=False).style.format({
        "Revenue":"₹{:,.0f}","Profit":"₹{:,.0f}","Recorded_Margin_pct":"{:.1f}%","Revenue_Share_pct":"{:.1f}%"
    }),use_container_width=True,hide_index=True)

with product_tab:
    st.markdown("### Product and category economics")
    product = current.groupby(["product_category","product_name"],as_index=False).agg(
        Revenue=("net_revenue_inr","sum"),Profit=("profit_inr","sum"),
        Units=("quantity","sum"),Orders=("order_id","nunique"))
    product["Recorded_Margin_pct"] = product.Profit/product.Revenue.replace(0,pd.NA)*100
    fig = px.scatter(product,x="Revenue",y="Recorded_Margin_pct",size="Units",color="product_category",
                     hover_name="product_name",title="Product revenue vs recorded-cost margin",template="plotly_white")
    fig.update_layout(xaxis_title="Net revenue (INR)",yaxis_title="Recorded-cost margin (%)")
    st.plotly_chart(fig,use_container_width=True)
    l,r = st.columns(2)
    with l:
        st.markdown("**Top 10 products by revenue**")
        st.dataframe(product.nlargest(10,"Revenue"),use_container_width=True,hide_index=True)
    with r:
        st.markdown("**Bottom 10 products by revenue**")
        st.dataframe(product.nsmallest(10,"Revenue"),use_container_width=True,hide_index=True)

with recommendations:
    st.markdown("### Business actions to investigate")
    st.caption("These are evidence-led investigation prompts derived from the synthetic scenario, not approved operational recommendations.")
    region_summary = current.groupby("region",as_index=False).agg(Revenue=("net_revenue_inr","sum"),Profit=("profit_inr","sum"))
    region_summary["Margin"] = region_summary.Profit/region_summary.Revenue*100
    low_margin_region = region_summary.sort_values("Margin").iloc[0]
    high_revenue_region = region_summary.sort_values("Revenue",ascending=False).iloc[0]
    category_summary = current.groupby("product_category",as_index=False).agg(Revenue=("net_revenue_inr","sum"),Profit=("profit_inr","sum"))
    category_summary["Margin"] = category_summary.Profit/category_summary.Revenue*100
    low_margin_cat = category_summary.sort_values("Margin").iloc[0]
    high_rev_cat = category_summary.sort_values("Revenue",ascending=False).iloc[0]
    st.markdown(f"""
    **1. Review regional margin drivers**  
    {low_margin_region['region']} has the lowest recorded-cost margin in the current filtered view ({low_margin_region['Margin']:.1f}%). Validate cost assumptions, discount mix and product mix before taking action.

    **2. Understand regional scale**  
    {high_revenue_region['region']} leads net revenue in this filtered view. Check whether its margin and service capacity remain healthy as volume grows.

    **3. Investigate category economics**  
    {low_margin_cat['product_category']} has the lowest recorded-cost margin ({low_margin_cat['Margin']:.1f}%). Examine product-level cost, discounting and volume rather than assuming the category should be reduced.

    **4. Validate the revenue leader**  
    {high_rev_cat['product_category']} is the largest category by net revenue. Compare its profit contribution and margin before prioritizing it.
    """)
    st.warning("No causal conclusions can be drawn from these synthetic records. Validate all hypotheses using real company data and authorized stakeholders.")

with definitions:
    st.markdown("### KPI definitions")
    st.write("""
    - **Net Revenue:** Gross Sales − Discount Amount.
    - **Recorded Profit:** Net Revenue − Recorded Product Cost.
    - **Recorded-Cost Margin:** Recorded Profit ÷ Net Revenue × 100.
    - **Orders:** Distinct order IDs.
    - **Average Order Value:** Net Revenue ÷ Distinct Orders.
    - **Prior-period change:** (Current metric − Previous equal-length window metric) ÷ Previous metric × 100.
    """)
    st.markdown("### Data profile")
    st.write(f"{len(df):,} synthetic records | {len(df.columns)} columns | {df.order_date.min().date()} to {df.order_date.max().date()}")
    st.markdown("### Limitations")
    st.write("""
    - Dataset is synthetic and represents no real customers, company or market.
    - Recorded profit excludes overheads, taxes, shipping, returns and payment fees; it is not operating profit or net income.
    - Prior-period comparison can be unavailable where the selected window has no preceding records.
    - Map points use approximate city coordinates and synthetic aggregated values.
    - Recommendations are hypotheses for further investigation, not approved business decisions.
    """)
    st.download_button("Download current filtered data",current.to_csv(index=False).encode("utf-8"),
                       "filtered_sales_data.csv","text/csv")

st.markdown("---")
st.caption("SALES KPI INTELLIGENCE  |  PORTFOLIO SIMULATION  |  SYNTHETIC DATA ONLY")
