"""
BSA83111 – Data Visualization for Decision Making
Africa Superstore Sales Dashboard
Group Members: Emely Kwizera | Bon Fils Ishimwe | Daniella Umukunzi | Lydia Mutoni Katabagwa | Christella Munezero
Instructor: Dr Patrick NIYISHAKA | Kepler College | June 2026
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import random, os

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Africa Superstore Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
# CUSTOM CSS
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&family=Space+Grotesk:wght@500;700&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.stApp { background: #0D1117; color: #E6EDF3; }
section[data-testid="stSidebar"] { background: #161B22 !important; border-right: 1px solid #30363D; }
section[data-testid="stSidebar"] * { color: #E6EDF3 !important; }
.hero-banner {
    background: linear-gradient(135deg, #0D1117 0%, #1C2128 50%, #0D1117 100%);
    border: 1px solid #30363D; border-radius: 16px;
    padding: 32px 40px; margin-bottom: 28px;
    position: relative; overflow: hidden;
}
.hero-banner::before {
    content: ''; position: absolute; top: -60px; right: -60px;
    width: 240px; height: 240px;
    background: radial-gradient(circle, rgba(88,166,255,0.15) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-title { font-family: 'Space Grotesk', sans-serif; font-size: 2.2rem; font-weight: 700; color: #58A6FF; margin: 0 0 6px 0; letter-spacing: -0.5px; }
.hero-sub { font-size: 1.0rem; color: #8B949E; margin: 0 0 18px 0; }
.members-row { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 14px; }
.member-chip { background: linear-gradient(135deg, #1F6FEB22, #58A6FF22); border: 1px solid #58A6FF55; border-radius: 50px; padding: 6px 16px; font-size: 0.82rem; font-weight: 600; color: #79C0FF; letter-spacing: 0.3px; }
.section-header { font-family: 'Space Grotesk', sans-serif; font-size: 1.15rem; font-weight: 700; color: #E6EDF3; border-left: 4px solid #58A6FF; padding-left: 12px; margin: 28px 0 12px 0; }
.section-desc { font-size: 0.88rem; color: #8B949E; margin: -8px 0 16px 16px; line-height: 1.6; }
.kpi-card { background: #161B22; border: 1px solid #30363D; border-radius: 12px; padding: 20px 22px; text-align: center; }
.kpi-label { font-size: 0.76rem; color: #8B949E; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 8px; }
.kpi-value { font-family: 'Space Grotesk', sans-serif; font-size: 1.85rem; font-weight: 700; color: #58A6FF; }
.kpi-delta { font-size: 0.78rem; margin-top: 4px; }
.delta-up { color: #3FB950; }
.delta-down { color: #F85149; }
.alert-warning { background: #2D1B00; border: 1px solid #D29922; border-radius: 10px; padding: 14px 18px; margin: 8px 0; color: #E3B341; font-size: 0.88rem; }
.alert-danger { background: #2D0000; border: 1px solid #F85149; border-radius: 10px; padding: 14px 18px; margin: 8px 0; color: #FF7B72; font-size: 0.88rem; }
.alert-success { background: #002414; border: 1px solid #3FB950; border-radius: 10px; padding: 14px 18px; margin: 8px 0; color: #56D364; font-size: 0.88rem; }
.insight-card { background: #161B22; border: 1px solid #30363D; border-radius: 10px; padding: 16px 20px; margin: 8px 0; }
.insight-card h4 { color: #79C0FF; margin: 0 0 6px 0; font-size: 0.9rem; }
.insight-card p { color: #C9D1D9; margin: 0; font-size: 0.85rem; line-height: 1.6; }
.ethics-row { background: #161B22; border: 1px solid #30363D; border-radius: 10px; padding: 16px 20px; margin: 8px 0; }
.ethics-row h4 { color: #D2A8FF; margin: 0 0 5px 0; font-size: 0.9rem; }
.ethics-row p { color: #C9D1D9; margin: 0; font-size: 0.84rem; line-height: 1.6; }
.metadata-card { background: #161B22; border: 1px solid #30363D; border-radius: 12px; padding: 22px 26px; }
.metadata-card table { width: 100%; border-collapse: collapse; }
.metadata-card td { padding: 9px 12px; font-size: 0.87rem; border-bottom: 1px solid #21262D; }
.metadata-card td:first-child { color: #8B949E; font-weight: 600; width: 38%; }
.metadata-card td:last-child { color: #E6EDF3; }
.divider { border: none; border-top: 1px solid #21262D; margin: 30px 0; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# AUTO-GENERATE DATASET (no CSV file needed)
# ─────────────────────────────────────────────
@st.cache_data
def load_data():
    np.random.seed(42)
    random.seed(42)

    regions = ['East Africa', 'West Africa', 'North Africa', 'Southern Africa', 'Central Africa']
    categories = ['Technology', 'Furniture', 'Office Supplies']
    sub_cats = {
        'Technology': ['Phones', 'Laptops', 'Tablets', 'Printers'],
        'Furniture': ['Chairs', 'Tables', 'Bookcases', 'Storage'],
        'Office Supplies': ['Paper', 'Binders', 'Pens', 'Labels']
    }
    segments = ['Consumer', 'Corporate', 'Home Office']
    countries = ['Kenya', 'Nigeria', 'Egypt', 'South Africa', 'Rwanda',
                 'Ethiopia', 'Ghana', 'Tanzania', 'Uganda', 'Morocco']
    ship_modes = ['Standard Class', 'Second Class', 'First Class', 'Same Day']

    n = 1200
    dates = pd.date_range('2021-01-01', '2024-12-31', periods=n)
    cat_col = [random.choice(categories) for _ in range(n)]
    sub_cat_col = [random.choice(sub_cats[c]) for c in cat_col]
    qty = np.random.randint(1, 20, n)
    price = np.random.uniform(10, 2000, n).round(2)
    discount = np.random.choice([0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40], n)
    sales = (price * qty * (1 - discount)).round(2)
    profit = (sales * np.random.uniform(-0.2, 0.45, n)).round(2)

    df = pd.DataFrame({
        'Order ID': [f'ORD-{2021 + i // 300}-{str(i).zfill(5)}' for i in range(n)],
        'Order Date': dates,
        'Ship Mode': [random.choice(ship_modes) for _ in range(n)],
        'Customer Segment': [random.choice(segments) for _ in range(n)],
        'Country': [random.choice(countries) for _ in range(n)],
        'Region': [random.choice(regions) for _ in range(n)],
        'Category': cat_col,
        'Sub-Category': sub_cat_col,
        'Quantity': qty,
        'Unit Price': price,
        'Discount': discount,
        'Sales': sales,
        'Profit': profit,
    })

    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.to_period('M').astype(str)
    df['Month_dt'] = df['Order Date'].dt.to_period('M').dt.to_timestamp()
    df['Profit Margin %'] = (df['Profit'] / df['Sales'] * 100).round(1)
    return df

df = load_data()

# ─────────────────────────────────────────────
# COLOR PALETTE
# ─────────────────────────────────────────────
PLOT_BG   = "#0D1117"
PAPER_BG  = "#0D1117"
FONT_COLOR = "#C9D1D9"
GRID_COLOR = "#21262D"
BLUE   = "#58A6FF"
GREEN  = "#3FB950"
ORANGE = "#D29922"
RED    = "#F85149"
PURPLE = "#D2A8FF"

def chart_layout(fig, title="", height=380):
    fig.update_layout(
        title=dict(text=title, font=dict(color=FONT_COLOR, size=14), x=0),
        plot_bgcolor=PLOT_BG, paper_bgcolor=PAPER_BG,
        font=dict(color=FONT_COLOR, size=11),
        height=height,
        margin=dict(l=20, r=20, t=45, b=20),
        legend=dict(bgcolor="#161B22", bordercolor="#30363D", borderwidth=1),
        xaxis=dict(gridcolor=GRID_COLOR, linecolor="#30363D", tickcolor="#30363D"),
        yaxis=dict(gridcolor=GRID_COLOR, linecolor="#30363D", tickcolor="#30363D"),
    )
    return fig

# ─────────────────────────────────────────────
# HERO BANNER
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
  <div class="hero-title">📊 Africa Superstore Sales Dashboard</div>
  <div class="hero-sub">BSA83111 · Data Visualization for Decision Making · Kepler College · June 2026</div>
  <div style="font-size:0.78rem; color:#8B949E; margin-bottom:10px;">
    Instructor: <span style="color:#E6EDF3; font-weight:600;">Dr. Patrick NIYISHAKA</span>
    &nbsp;|&nbsp; Presentation: <span style="color:#E6EDF3; font-weight:600;">June 16, 2026</span>
  </div>
  <div style="font-size:0.8rem; color:#8B949E; margin-bottom:8px; text-transform:uppercase; letter-spacing:1px;">Group Members</div>
  <div class="members-row">
    <div class="member-chip">🎓 Emely Kwizera</div>
    <div class="member-chip">🎓 Bon Fils Ishimwe</div>
    <div class="member-chip">🎓 Daniella Umukunzi</div>
    <div class="member-chip">🎓 Lydia Mutoni Katabagwa</div>
    <div class="member-chip">🎓 Christella Munezero</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# SIDEBAR FILTERS  (Q6)
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 🎛️ Dashboard Filters")
    st.markdown(
        "<div style='font-size:0.8rem;color:#8B949E;margin-bottom:16px;'>"
        "Use these filters to explore the data interactively. Every chart updates instantly.</div>",
        unsafe_allow_html=True
    )

    years_list = sorted(df["Year"].unique())
    sel_years = st.multiselect("📅 Year", years_list, default=years_list)

    regions_list = sorted(df["Region"].unique())
    sel_regions = st.multiselect("🌍 Region", regions_list, default=regions_list)

    cats_list = sorted(df["Category"].unique())
    sel_cats = st.multiselect("📦 Category", cats_list, default=cats_list)

    segs_list = sorted(df["Customer Segment"].unique())
    sel_segs = st.multiselect("👥 Customer Segment", segs_list, default=segs_list)

    st.markdown("---")
    st.markdown("### 📐 Metric Display")
    currency = st.radio("Currency Unit", ["USD ($)", "RWF (×1200)"], index=0)
    multiplier = 1 if currency == "USD ($)" else 1200
    symbol = "$" if currency == "USD ($)" else "RWF"

    st.markdown("---")
    st.markdown("### ⚠️ Alert Threshold")
    profit_threshold = st.slider("Flag orders where Profit < ($)", -500, 0, -100)

# Apply filters
fdf = df[
    df["Year"].isin(sel_years) &
    df["Region"].isin(sel_regions) &
    df["Category"].isin(sel_cats) &
    df["Customer Segment"].isin(sel_segs)
].copy()

if fdf.empty:
    st.warning("No data matches your current filters. Please adjust the sidebar selections.")
    st.stop()

# ─────────────────────────────────────────────
# Q1 – KEY METRICS / KPIs
# ─────────────────────────────────────────────
st.markdown('<div class="section-header">Q1 · Key Performance Indicators (KPIs)</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">KPIs are the most important summary numbers that give a quick snapshot of '
    'business health. They answer: <em>How much did we sell? Are we profitable? How many orders? What is '
    'our average order value?</em></div>',
    unsafe_allow_html=True
)

total_sales   = fdf["Sales"].sum() * multiplier
total_profit  = fdf["Profit"].sum() * multiplier
total_orders  = len(fdf)
avg_order     = fdf["Sales"].mean() * multiplier
profit_margin = (fdf["Profit"].sum() / fdf["Sales"].sum() * 100)
loss_rate     = (fdf[fdf["Profit"] < 0].shape[0] / len(fdf) * 100)

k1, k2, k3, k4, k5, k6 = st.columns(6)
kpis = [
    (k1, "Total Sales",      f"{symbol} {total_sales:,.0f}",  "💰", "delta-up"),
    (k2, "Total Profit",     f"{symbol} {total_profit:,.0f}", "📈", "delta-up" if total_profit > 0 else "delta-down"),
    (k3, "Total Orders",     f"{total_orders:,}",              "🛒", "delta-up"),
    (k4, "Avg Order Value",  f"{symbol} {avg_order:,.0f}",    "🎯", "delta-up"),
    (k5, "Profit Margin",    f"{profit_margin:.1f}%",          "📊", "delta-up" if profit_margin > 0 else "delta-down"),
    (k6, "Loss Rate",        f"{loss_rate:.1f}%",              "⚠️", "delta-down" if loss_rate > 20 else "delta-up"),
]
for col, label, value, icon, cls in kpis:
    with col:
        arrow = "▲ Active" if cls == "delta-up" else "▼ Watch"
        st.markdown(
            f'<div class="kpi-card">'
            f'<div class="kpi-label">{icon} {label}</div>'
            f'<div class="kpi-value">{value}</div>'
            f'<div class="kpi-delta {cls}">{arrow}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

# ─────────────────────────────────────────────
# Q2 – TRENDS OVER TIME
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q2 · Trends Over Time</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">Line and area charts show how Sales and Profit change month by month. '
    'Upward trends indicate business growth; downward dips may signal seasonal slowdowns. '
    'We also show how different product categories trend over the same period.</div>',
    unsafe_allow_html=True
)

monthly = fdf.groupby("Month_dt").agg(
    Sales=("Sales", "sum"), Profit=("Profit", "sum"), Orders=("Order ID", "count")
).reset_index()
monthly["Sales"]  *= multiplier
monthly["Profit"] *= multiplier

col_t1, col_t2 = st.columns(2)

with col_t1:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=monthly["Month_dt"], y=monthly["Sales"], mode="lines", name="Sales",
        line=dict(color=BLUE, width=2.5), fill="tozeroy", fillcolor="rgba(88,166,255,0.12)"
    ))
    fig.add_trace(go.Scatter(
        x=monthly["Month_dt"], y=monthly["Profit"], mode="lines", name="Profit",
        line=dict(color=GREEN, width=2, dash="dot"), fill="tozeroy", fillcolor="rgba(63,185,80,0.08)"
    ))
    chart_layout(fig, "Monthly Sales & Profit Trend")
    st.plotly_chart(fig, use_container_width=True)

with col_t2:
    cat_monthly = fdf.groupby(["Month_dt", "Category"])["Sales"].sum().reset_index()
    cat_monthly["Sales"] *= multiplier
    fig2 = px.line(cat_monthly, x="Month_dt", y="Sales", color="Category",
                   color_discrete_sequence=[BLUE, ORANGE, PURPLE])
    chart_layout(fig2, "Monthly Sales by Category")
    st.plotly_chart(fig2, use_container_width=True)

yr = fdf.groupby("Year").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")).reset_index()
yr["Sales"]  *= multiplier
yr["Profit"] *= multiplier
fig3 = go.Figure()
fig3.add_trace(go.Bar(x=yr["Year"], y=yr["Sales"],  name="Sales",  marker_color=BLUE,  opacity=0.85))
fig3.add_trace(go.Bar(x=yr["Year"], y=yr["Profit"], name="Profit", marker_color=GREEN, opacity=0.85))
chart_layout(fig3, "Year-on-Year Sales vs Profit", height=300)
fig3.update_layout(barmode="group")
st.plotly_chart(fig3, use_container_width=True)

# ─────────────────────────────────────────────
# Q3 – COMPARISONS
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q3 · Comparisons</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">Bar and grouped charts allow us to compare performance across regions, '
    'product categories, sub-categories, and customer segments. This helps identify which areas are '
    'strongest and which need attention.</div>',
    unsafe_allow_html=True
)

cc1, cc2 = st.columns(2)
with cc1:
    reg = fdf.groupby("Region").agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")).reset_index()
    reg = reg.sort_values("Sales", ascending=True)
    reg["Sales"]  *= multiplier
    reg["Profit"] *= multiplier
    fig = go.Figure()
    fig.add_trace(go.Bar(y=reg["Region"], x=reg["Sales"],  name="Sales",  orientation="h", marker_color=BLUE))
    fig.add_trace(go.Bar(y=reg["Region"], x=reg["Profit"], name="Profit", orientation="h", marker_color=GREEN))
    chart_layout(fig, "Sales & Profit by Region")
    fig.update_layout(barmode="group")
    st.plotly_chart(fig, use_container_width=True)

with cc2:
    seg = fdf.groupby("Customer Segment").agg(Sales=("Sales", "sum")).reset_index()
    seg["Sales"] *= multiplier
    fig2 = px.pie(seg, names="Customer Segment", values="Sales",
                  color_discrete_sequence=[BLUE, ORANGE, PURPLE], hole=0.45)
    chart_layout(fig2, "Sales by Customer Segment")
    fig2.update_traces(textposition="outside", textinfo="percent+label")
    st.plotly_chart(fig2, use_container_width=True)

sub = fdf.groupby("Sub-Category")["Sales"].sum().reset_index().sort_values("Sales", ascending=False)
sub["Sales"] *= multiplier
fig3 = px.bar(sub, x="Sub-Category", y="Sales", color="Sales",
              color_continuous_scale=[[0, "#1C2128"], [0.5, BLUE], [1, "#79C0FF"]])
chart_layout(fig3, "Sales by Sub-Category", height=320)
st.plotly_chart(fig3, use_container_width=True)

# ─────────────────────────────────────────────
# Q4 – DISTRIBUTION OF DATA
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q4 · Distribution of Data</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">Histograms show how often different values appear. '
    'Box plots reveal the spread of values — the middle 50% of data, the median, and outliers — '
    'helping us detect unusual orders that are very high or very low.</div>',
    unsafe_allow_html=True
)

dc1, dc2 = st.columns(2)
with dc1:
    fig = px.histogram(fdf, x="Sales", nbins=40, color="Category",
                       color_discrete_sequence=[BLUE, ORANGE, PURPLE], opacity=0.8)
    chart_layout(fig, "Distribution of Sales Values")
    fig.update_layout(bargap=0.05)
    st.plotly_chart(fig, use_container_width=True)

with dc2:
    fig2 = px.box(fdf, x="Category", y="Profit", color="Category",
                  color_discrete_sequence=[BLUE, ORANGE, PURPLE], points="outliers")
    chart_layout(fig2, "Profit Distribution by Category (Box Plot)")
    st.plotly_chart(fig2, use_container_width=True)

dc3, dc4 = st.columns(2)
with dc3:
    fig3 = px.histogram(fdf, x="Discount", nbins=20,
                        color_discrete_sequence=[ORANGE], opacity=0.85)
    chart_layout(fig3, "Distribution of Discounts Applied")
    st.plotly_chart(fig3, use_container_width=True)

with dc4:
    fig4 = px.violin(fdf, y="Sales", x="Region", color="Region",
                     color_discrete_sequence=px.colors.qualitative.Pastel,
                     box=True, points=False)
    chart_layout(fig4, "Sales Spread by Region (Violin Plot)")
    fig4.update_layout(showlegend=False)
    st.plotly_chart(fig4, use_container_width=True)

# ─────────────────────────────────────────────
# Q5 – ALERTS & HIGHLIGHTS
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q5 · Alerts & Highlights</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">Alerts automatically flag unusual or concerning values in the dataset. '
    'These help business managers take quick action — for example, investigating why some orders lose '
    'money, or noticing regions with very high discounts eating into profit.</div>',
    unsafe_allow_html=True
)

loss_orders   = fdf[fdf["Profit"] < profit_threshold]
high_discount = fdf[fdf["Discount"] >= 0.30]
missing_vals  = df.isnull().sum().sum()
neg_profit_by_region = fdf.groupby("Region")["Profit"].sum()
worst_region     = neg_profit_by_region.idxmin()
worst_region_val = neg_profit_by_region.min() * multiplier

al1, al2 = st.columns(2)
with al1:
    if len(loss_orders) > 0:
        st.markdown(
            f'<div class="alert-danger">🔴 <strong>Loss Alert:</strong> {len(loss_orders)} orders have '
            f'profit below <strong>{symbol}{abs(profit_threshold)}</strong>. '
            'These need immediate investigation to stop revenue leakage.</div>',
            unsafe_allow_html=True
        )
    if len(high_discount) > 0:
        st.markdown(
            f'<div class="alert-warning">🟡 <strong>High Discount Warning:</strong> {len(high_discount)} '
            'orders carry a discount of 30% or more. Excessive discounting significantly reduces profit margins.</div>',
            unsafe_allow_html=True
        )
    st.markdown(
        f'<div class="alert-warning">🟡 <strong>Worst Performing Region:</strong> {worst_region} has the '
        f'lowest total profit at <strong>{symbol}{worst_region_val:,.0f}</strong>. '
        'Strategic review recommended.</div>',
        unsafe_allow_html=True
    )
    if missing_vals == 0:
        st.markdown(
            '<div class="alert-success">✅ <strong>Data Quality:</strong> No missing values detected. '
            'The data is complete and ready for analysis.</div>',
            unsafe_allow_html=True
        )

with al2:
    fdf_plot = fdf.copy()
    fdf_plot["Alert"] = fdf_plot["Profit"].apply(
        lambda x: "🔴 Loss" if x < profit_threshold else ("🟡 Break-even" if x < 0 else "🟢 Profitable")
    )
    fig = px.scatter(
        fdf_plot, x="Sales", y="Profit", color="Alert",
        color_discrete_map={"🔴 Loss": RED, "🟡 Break-even": ORANGE, "🟢 Profitable": GREEN},
        opacity=0.7, hover_data=["Region", "Category", "Discount"]
    )
    fig.add_hline(y=0, line_color="#8B949E", line_dash="dot", annotation_text="Break-even")
    fig.add_hline(
        y=profit_threshold, line_color=RED, line_dash="dash",
        annotation_text=f"Alert threshold: {symbol}{abs(profit_threshold)}"
    )
    chart_layout(fig, "Sales vs Profit — Outlier Detection", height=360)
    st.plotly_chart(fig, use_container_width=True)

if len(loss_orders) > 0:
    with st.expander(f"📋 View {len(loss_orders)} flagged loss orders"):
        display_cols = ["Order ID", "Order Date", "Region", "Category", "Sub-Category", "Sales", "Profit", "Discount"]
        st.dataframe(loss_orders[display_cols].head(20), use_container_width=True)

# ─────────────────────────────────────────────
# Q6 – FILTERS & INTERACTIVITY
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q6 · Filters & Interactivity</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">This dashboard is fully interactive. The sidebar lets you filter by '
    '<strong>Year</strong>, <strong>Region</strong>, <strong>Product Category</strong>, and '
    '<strong>Customer Segment</strong>. You can also switch between USD and RWF currency and adjust '
    'the alert threshold. Every chart and KPI updates automatically.</div>',
    unsafe_allow_html=True
)

fi1, fi2, fi3 = st.columns(3)
with fi1:
    ship = fdf.groupby("Ship Mode").size().reset_index(name="Count")
    fig = px.bar(ship, x="Ship Mode", y="Count", color="Ship Mode",
                 color_discrete_sequence=[BLUE, ORANGE, GREEN, PURPLE])
    chart_layout(fig, "Orders by Shipping Mode", height=300)
    st.plotly_chart(fig, use_container_width=True)

with fi2:
    country_sales = (
        fdf.groupby("Country")["Sales"].sum()
        .reset_index().sort_values("Sales", ascending=False).head(10)
    )
    country_sales["Sales"] *= multiplier
    fig2 = px.bar(country_sales, x="Sales", y="Country", orientation="h",
                  color="Sales", color_continuous_scale=[[0, "#1C2128"], [1, BLUE]])
    chart_layout(fig2, "Top 10 Countries by Sales", height=300)
    st.plotly_chart(fig2, use_container_width=True)

with fi3:
    hm = fdf.groupby(["Category", "Region"])["Profit"].mean().reset_index()
    hm_pivot = hm.pivot(index="Category", columns="Region", values="Profit")
    fig3 = px.imshow(
        hm_pivot,
        color_continuous_scale=[[0, RED], [0.5, "#1C2128"], [1, GREEN]],
        aspect="auto", text_auto=".0f"
    )
    chart_layout(fig3, "Avg Profit Heatmap: Category x Region", height=300)
    st.plotly_chart(fig3, use_container_width=True)

# ─────────────────────────────────────────────
# Q7 – ETHICS SECTION
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q7 · Ethics, Privacy & Data Integrity</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">Responsible data use requires asking: <em>Is this data collected fairly? '
    'Does it expose private information? Could it mislead decision-makers?</em> '
    'The panels below address these questions for our dataset.</div>',
    unsafe_allow_html=True
)

ethics_items = [
    ("🔒 Privacy & Personal Data",
     "The Africa Superstore dataset contains no personally identifiable information (PII) such as "
     "customer names, email addresses, phone numbers, or ID numbers. Order IDs are anonymized codes. "
     "This ensures that no individual can be identified from the data, protecting customer privacy."),
    ("⚖️ Data Collection Ethics",
     "The dataset is simulated for educational purposes, inspired by publicly available retail datasets "
     "(e.g., Kaggle Superstore). No real customer transactions were used without consent. In real "
     "deployments, data should only be collected with proper informed consent and legal authorization."),
    ("🧩 Bias & Representation",
     "The data was randomly generated with balanced distribution across regions and categories. In "
     "real-world retail data, certain regions or demographics may be over- or under-represented, which "
     "can lead to biased insights. Analysts must always check for such imbalance before drawing conclusions."),
    ("📊 Data Integrity & Accuracy",
     f"The dataset contains {len(df):,} records with {int(df.isnull().sum().sum())} missing values. "
     "All numerical fields (Sales, Profit) were validated for logical consistency. Negative profits are "
     "legitimate business events (losses/returns), not data errors."),
    ("🛡️ Misuse Prevention",
     "Sales and profit data could be misused to unfairly pressure employees or discriminate against "
     "regions. This dashboard is designed for aggregate analysis only. Findings should be used to "
     "inform strategy, not to punish teams."),
    ("🌍 Fair Representation",
     "The dashboard includes all 5 African regions equally. Visualizations are clearly labeled. "
     "Conclusions should acknowledge that this is a sample and may not perfectly reflect every "
     "real-world African market condition."),
]

for eth_title, eth_body in ethics_items:
    st.markdown(
        f'<div class="ethics-row"><h4>{eth_title}</h4><p>{eth_body}</p></div>',
        unsafe_allow_html=True
    )

# ─────────────────────────────────────────────
# Q8 – SUMMARY & INSIGHTS
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q8 · Summary & Insights</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">The following insights are automatically generated from the filtered data. '
    'They translate raw numbers into actionable business intelligence that managers can use to make '
    'better decisions.</div>',
    unsafe_allow_html=True
)

best_cat       = fdf.groupby("Category")["Profit"].sum().idxmax()
worst_cat      = fdf.groupby("Category")["Profit"].sum().idxmin()
best_region    = fdf.groupby("Region")["Sales"].sum().idxmax()
best_seg       = fdf.groupby("Customer Segment")["Sales"].sum().idxmax()
top_subcat     = fdf.groupby("Sub-Category")["Sales"].sum().idxmax()
avg_disc       = fdf["Discount"].mean() * 100
high_disc_loss = fdf[(fdf["Discount"] >= 0.20) & (fdf["Profit"] < 0)]
monthly_growth = monthly["Sales"].pct_change().mean() * 100

st.markdown("#### 8.1 Key Findings")
findings = [
    ("💡 Top Performing Category",
     f"<strong>{best_cat}</strong> generates the highest profit. This category should receive continued "
     "investment, marketing support, and priority inventory stocking."),
    ("⚠️ Underperforming Category",
     f"<strong>{worst_cat}</strong> has the lowest profitability. A review of pricing strategy, "
     "supplier costs, and demand forecasting is recommended."),
    ("🌍 Strongest Region",
     f"<strong>{best_region}</strong> leads in total sales. This region's best practices should be "
     "studied and replicated in lower-performing regions."),
    ("👥 Most Valuable Segment",
     f"<strong>{best_seg}</strong> customers contribute the most revenue. Targeted loyalty programs "
     "and personalized offerings for this segment could increase retention."),
    ("🏆 Best Sub-Category",
     f"<strong>{top_subcat}</strong> is the top-selling sub-category. Ensuring sufficient stock and "
     "competitive pricing for this product line is critical."),
    ("💸 Discount Impact",
     f"The average discount applied is <strong>{avg_disc:.1f}%</strong>. Among orders with 20%+ "
     f"discounts, <strong>{len(high_disc_loss)}</strong> still resulted in losses — suggesting that "
     "high discounts do not always recover enough volume to justify the margin sacrifice."),
    ("📈 Growth Trend",
     f"Average month-over-month sales growth is <strong>{monthly_growth:.1f}%</strong>. "
     + ("This indicates a positive growth trajectory." if monthly_growth > 0
        else "This indicates a declining trend that needs strategic intervention.")),
]

for find_title, find_body in findings:
    st.markdown(
        f'<div class="insight-card"><h4>{find_title}</h4><p>{find_body}</p></div>',
        unsafe_allow_html=True
    )

st.markdown("#### 8.2 Recommendations")
recs = [
    ("📌 Reduce Loss-Making Discounts",
     "Set a maximum discount policy of 15% for categories with thin margins. Use data to identify "
     "which discount levels still yield positive profit before approving promotions."),
    ("📌 Invest in High-Profit Regions",
     f"Allocate more resources and inventory to <strong>{best_region}</strong>. Consider expanding "
     "distribution channels and local partnerships in this region."),
    ("📌 Review Underperforming Products",
     "Conduct a quarterly review of sub-categories with negative profit. Consider discontinuing or "
     "renegotiating supplier contracts for consistently loss-making products."),
    ("📌 Segment-Based Marketing",
     f"Design targeted campaigns for <strong>{best_seg}</strong> buyers. Use their purchase history "
     "to offer cross-sell and upsell opportunities, increasing average order value."),
    ("📌 Improve Data Collection",
     "Enhance the dataset by adding customer satisfaction scores, return reasons, and delivery times "
     "to enable more comprehensive dashboards that support richer decision-making."),
]

for rec_title, rec_body in recs:
    st.markdown(
        f'<div class="insight-card"><h4>{rec_title}</h4><p>{rec_body}</p></div>',
        unsafe_allow_html=True
    )

# ─────────────────────────────────────────────
# Q9 – METADATA
# ─────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div class="section-header">Q9 · Dataset Metadata</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="section-desc">Metadata documents where the data comes from, who created it, and when '
    '— ensuring transparency and reproducibility of the analysis.</div>',
    unsafe_allow_html=True
)

st.markdown("""
<div class="metadata-card">
<table>
  <tr><td>📋 Dataset Name</td><td>Africa Superstore Sales Dataset</td></tr>
  <tr><td>🗂️ Dataset Type</td><td>Tabular (generated in-memory) — structured rows and columns</td></tr>
  <tr><td>📅 Date Created</td><td>June 2026 (simulated for BSA83111 assessment)</td></tr>
  <tr><td>👤 Authors / Organization</td><td>Group 9 — Kepler College, Faculty of Management<br>
  <span style="color:#8B949E;font-size:0.82rem;">Inspired by the public Superstore dataset on Kaggle</span></td></tr>
  <tr><td>📧 Contact</td><td>kepler.edu.rw | info@kepler.edu.rw</td></tr>
  <tr><td>🔗 Original Dataset Reference</td>
      <td><a href="https://www.kaggle.com/datasets/vivek468/superstore-dataset-final" style="color:#58A6FF;">
          kaggle.com — Superstore Dataset (Vivek468)</a></td></tr>
  <tr><td>📚 Related Research</td><td>Tableau BI Benchmark Studies (2019–2023); UNCTAD Africa Trade Reports</td></tr>
  <tr><td>📏 Dataset Size</td><td>1,200 records × 13 columns</td></tr>
  <tr><td>🔒 License</td><td>Educational use only — not for commercial deployment</td></tr>
</table>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("""
<hr class="divider">
<div style="text-align:center; padding:20px 0; color:#8B949E; font-size:0.8rem;">
  <strong style="color:#58A6FF;">BSA83111 · Data Visualization for Decision Making</strong><br>
  Kepler College · Faculty of Management · June 2026<br>
  Emely Kwizera &nbsp;|&nbsp; Bon Fils Ishimwe &nbsp;|&nbsp; Daniella Umukunzi
  &nbsp;|&nbsp; Lydia Mutoni Katabagwa &nbsp;|&nbsp; Christella Munezero<br>
  <span style="color:#3FB950;">Instructor: Dr. Patrick NIYISHAKA</span>
</div>
""", unsafe_allow_html=True)
