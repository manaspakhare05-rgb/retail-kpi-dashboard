import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

st.set_page_config(page_title="Retail Sales & KPI Dashboard", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    np.random.seed(42)
    dates = pd.date_range("2026-01-01", "2026-12-31", freq="D")
    regions = ["West", "North", "South", "East"]
    categories = ["Electronics", "Apparel", "Home & Living", "Fitness"]
    segments = ["VIP Customers", "Regular Buyers", "New Customers"]
    
    rows = []
    for d in dates:
        for _ in range(np.random.randint(4, 9)):
            cat = np.random.choice(categories, p=[0.35, 0.30, 0.20, 0.15])
            reg = np.random.choice(regions)
            seg = np.random.choice(segments, p=[0.25, 0.50, 0.25])
            base = {"Electronics": 420, "Home & Living": 240, "Apparel": 130, "Fitness": 160}[cat]
            revenue = round(np.random.normal(base, base * 0.25), 2)
            margin = {"Electronics": 0.22, "Apparel": 0.45, "Home & Living": 0.35, "Fitness": 0.40}[cat]
            profit = round(revenue * margin, 2)
            rows.append([d, d.strftime("%Y-%m"), reg, cat, seg, max(revenue, 25), max(profit, 5)])
            
    return pd.DataFrame(rows, columns=["Date", "Month", "Region", "Category", "Segment", "Revenue", "Profit"])

df = load_data()

st.sidebar.header("🎛️ Dashboard Filters")
selected_regions = st.sidebar.multiselect("Select Region", df["Region"].unique(), default=df["Region"].unique())
selected_categories = st.sidebar.multiselect("Select Category", df["Category"].unique(), default=df["Category"].unique())
selected_segments = st.sidebar.multiselect("Customer Segment", df["Segment"].unique(), default=df["Segment"].unique())

filtered = df[
    (df["Region"].isin(selected_regions)) &
    (df["Category"].isin(selected_categories)) &
    (df["Segment"].isin(selected_segments))
]

st.title("📊 Executive Retail Sales & KPI Dashboard")
st.markdown("Interactive business performance tracker built with **Python, Streamlit & Plotly**")
st.divider()

total_rev = filtered["Revenue"].sum()
total_prof = filtered["Profit"].sum()
profit_margin = (total_prof / total_rev * 100) if total_rev > 0 else 0
total_orders = len(filtered)

k1, k2, k3, k4 = st.columns(4)
k1.metric("Total Revenue", f"${total_rev:,.0f}", "+12.4% YoY")
k2.metric("Total Profit", f"${total_prof:,.0f}", "+15.1% YoY")
k3.metric("Profit Margin", f"{profit_margin:.1f}%", "+1.8%")
k4.metric("Total Orders", f"{total_orders:,}", "+9.2%")

st.divider()

c1, c2 = st.columns((2, 1))
with c1:
    monthly = filtered.groupby("Month")[["Revenue", "Profit"]].sum().reset_index()
    fig_trend = px.line(monthly, x="Month", y=["Revenue", "Profit"], markers=True, title="Monthly Revenue & Profit Trend (2026)", color_discrete_sequence=["#00E676", "#448AFF"], template="plotly_dark")
    fig_trend.update_layout(height=360, margin=dict(l=20, r=20, t=45, b=20))
    st.plotly_chart(fig_trend, use_container_width=True)

with c2:
    cat_df = filtered.groupby("Category")["Revenue"].sum().reset_index()
    fig_cat = px.pie(cat_df, names="Category", values="Revenue", hole=0.45, title="Revenue Share by Category", color_discrete_sequence=px.colors.qualitative.Set2, template="plotly_dark")
    fig_cat.update_layout(height=360, margin=dict(l=20, r=20, t=45, b=20))
    st.plotly_chart(fig_cat, use_container_width=True)

c3, c4 = st.columns(2)
with c3:
    reg_df = filtered.groupby("Region")[["Revenue", "Profit"]].sum().reset_index()
    fig_reg = px.bar(reg_df, x="Region", y=["Revenue", "Profit"], barmode="group", title="Revenue vs. Profit by Region", color_discrete_sequence=["#B388FF", "#FFD740"], template="plotly_dark")
    fig_reg.update_layout(height=340, margin=dict(l=20, r=20, t=45, b=20))
    st.plotly_chart(fig_reg, use_container_width=True)

with c4:
    seg_df = filtered.groupby("Segment")["Revenue"].sum().reset_index()
    fig_seg = px.bar(seg_df, x="Revenue", y="Segment", orientation="h", title="Revenue by Customer Segment", color="Segment", color_discrete_sequence=["#00E676", "#448AFF", "#FF5252"], template="plotly_dark")
    fig_seg.update_layout(height=340, showlegend=False, margin=dict(l=20, r=20, t=45, b=20))
    st.plotly_chart(fig_seg, use_container_width=True)
