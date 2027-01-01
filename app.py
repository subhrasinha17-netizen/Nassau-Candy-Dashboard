
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Nassau Candy | Business Intelligence",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# 2. PROFESSIONAL DASHBOARD DESIGN
# =====================================================

st.markdown("""
<style>
.block-container {
    padding-top: 1rem;
    padding-bottom: 1rem;
    max-width: 100%;
}
h1 {
    color: #17365D;
    font-size: 32px !important;
}
h2, h3 {
    color: #24476B;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #EFF6FF, #FFFFFF);
    border: 1px solid #D5E3F0;
    border-radius: 12px;
    padding: 14px;
}
[data-testid="stMetricValue"] {
    color: #17365D;
    font-size: 25px;
}
.chart-note {
    background: #F1F5F9;
    padding: 9px 12px;
    border-left: 4px solid #2878B5;
    border-radius: 5px;
    font-size: 13px;
    color: #334155;
    margin-bottom: 12px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. LOAD DATA
# =====================================================

@st.cache_data
def load_data():
    df = pd.read_csv("Nassau Candy Distributor.csv")
    df.columns = df.columns.str.strip()

    required = [
        "Order Date", "Region", "Division", "Product Name",
        "Sales", "Gross Profit", "Units", "Order ID"
    ]

    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(
            "Missing required columns: " + ", ".join(missing)
        )

    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

    for col in ["Sales", "Gross Profit", "Units", "Cost"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df


try:
    df = load_data()
except Exception as e:
    st.error(f"Unable to load the dataset: {e}")
    st.stop()

# =====================================================
# 4. HEADER
# =====================================================

st.title("🍬 Nassau Candy Distributor")
st.subheader("Business Intelligence & Sales Analytics Dashboard")

st.markdown("""
An interactive overview of business performance, customer activity,
product contribution, regional distribution and profitability.
""")

st.divider()

# =====================================================
# 5. INTERACTIVE FILTERS
# =====================================================

st.sidebar.title("🎛️ Dashboard Filters")
st.sidebar.caption("Choose the data you want to analyse.")

regions = sorted(df["Region"].dropna().unique().tolist())
divisions = sorted(df["Division"].dropna().unique().tolist())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

selected_divisions = st.sidebar.multiselect(
    "Select Division",
    divisions,
    default=divisions
)

data = df[
    df["Region"].isin(selected_regions) &
    df["Division"].isin(selected_divisions)
].copy()

valid_dates = data["Order Date"].dropna()

if not valid_dates.empty:
    date_range = st.sidebar.date_input(
        "Select Order Date Range",
        value=(
            valid_dates.min().date(),
            valid_dates.max().date()
        )
    )

    if len(date_range) == 2:
        start_date, end_date = date_range

        if start_date > end_date:
            st.sidebar.error("Start date cannot be after end date.")
            st.stop()

        data = data[
            data["Order Date"].dt.date.between(
                start_date, end_date
            )
        ]

if data.empty:
    st.warning("No records found. Please change your filters.")
    st.stop()

# =====================================================
# 6. KPI CARDS
# =====================================================

total_sales = data["Sales"].sum()
total_profit = data["Gross Profit"].sum()
total_units = data["Units"].sum()
total_orders = data["Order ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100 if total_sales else 0
)

average_order_value = (
    total_sales / total_orders if total_orders else 0
)

st.markdown("## 📊 Key Performance Indicators")

st.caption(
    "These indicators provide a quick summary of the selected "
    "business data and help assess overall performance."
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("💰 Total Sales", f"${total_sales:,.2f}")
k2.metric("📈 Gross Profit", f"${total_profit:,.2f}")
k3.metric("📦 Units Sold", f"{total_units:,.0f}")
k4.metric("🧾 Total Orders", f"{total_orders:,}")

k5, k6 = st.columns(2)
k5.metric("Profit Margin", f"{profit_margin:.2f}%")
k6.metric("Average Order Value", f"${average_order_value:,.2f}")

st.divider()

# =====================================================
# 7. PREPARE CHART DATA
# =====================================================

monthly = data.dropna(subset=["Order Date"]).copy()

monthly["Month"] = (
    monthly["Order Date"].dt.to_period("M").astype(str)
)

monthly_summary = (
    monthly.groupby("Month", as_index=False)
    .agg({
        "Sales": "sum",
        "Gross Profit": "sum",
        "Units": "sum"
    })
)

regional = (
    data.groupby("Region", as_index=False)
    .agg({
        "Sales": "sum",
        "Gross Profit": "sum",
        "Units": "sum"
    })
)

products = (
    data.groupby("Product Name", as_index=False)
    .agg({
        "Sales": "sum",
        "Gross Profit": "sum",
        "Units": "sum"
    })
    .sort_values("Sales", ascending=False)
)

division = (
    data.groupby("Division", as_index=False)["Sales"]
    .sum()
)

if "State" in data.columns:
    states = (
        data.groupby("State", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )

if "Customer ID" in data.columns:
    customers = (
        data.groupby("Customer ID", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
        .head(10)
    )

# =====================================================
# 8. MONTHLY PERFORMANCE
# =====================================================

st.markdown("## 📈 Sales & Profitability Trends")

st.markdown("""
<div class="chart-note">
This section tracks changes in monthly sales, gross profit and units sold.
It helps identify stronger and weaker sales periods and observe how
profitability moves alongside revenue.
</div>
""", unsafe_allow_html=True)

c1, c2 = st.columns(2)

with c1:
    fig1 = go.Figure()

    fig1.add_trace(go.Scatter(
        x=monthly_summary["Month"],
        y=monthly_summary["Sales"],
        name="Sales",
        mode="lines+markers",
        line=dict(color="#1677C8", width=3)
    ))

    fig1.add_trace(go.Scatter(
        x=monthly_summary["Month"],
        y=monthly_summary["Gross Profit"],
        name="Gross Profit",
        mode="lines+markers",
        line=dict(color="#E28A35", width=3)
    ))

    fig1.update_layout(
        title="Monthly Sales vs Gross Profit",
        height=300,
        template="plotly_white",
        margin=dict(l=15, r=15, t=50, b=15),
        legend_title_text=""
    )

    st.plotly_chart(fig1, use_container_width=True)

with c2:
    fig2 = px.bar(
        monthly_summary,
        x="Month",
        y="Units",
        title="Monthly Units Sold",
        color="Units",
        color_continuous_scale="Teal"
    )

    fig2.update_layout(
        height=300,
        template="plotly_white",
        margin=dict(l=15, r=15, t=50, b=15)
    )

    st.plotly_chart(fig2, use_container_width=True)

# =====================================================
# 9. REGIONAL ANALYSIS
# =====================================================

st.markdown("## 🌍 Regional Business Performance")

st.markdown("""
<div class="chart-note">
Regional analysis compares sales, profit and unit volume across
geographical markets. It helps identify which regions contribute
the most to the business.
</div>
""", unsafe_allow_html=True)

c3, c4 = st.columns(2)

with c3:
    fig3 = px.bar(
        regional,
        x="Region",
        y="Sales",
        color="Region",
        title="Sales Contribution by Region",
        text_auto=".2s"
    )

    fig3.update_layout(
        height=300,
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig3, use_container_width=True)

with c4:
    fig4 = px.bar(
        regional,
        x="Region",
        y="Gross Profit",
        color="Region",
        title="Gross Profit by Region"
    )

    fig4.update_layout(
        height=300,
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig4, use_container_width=True)

# =====================================================
# 10. PRODUCT ANALYSIS
# =====================================================

st.markdown("## 🍫 Product Performance Analysis")

st.markdown("""
<div class="chart-note">
Product analysis identifies the products contributing most to revenue
and profit. Units sold provide another perspective on product demand.
</div>
""", unsafe_allow_html=True)

c5, c6 = st.columns(2)

with c5:
    fig5 = px.bar(
        products.sort_values("Sales"),
        x="Sales",
        y="Product Name",
        orientation="h",
        color="Sales",
        title="Product-wise Sales",
        color_continuous_scale="Blues"
    )

    fig5.update_layout(
        height=350,
        template="plotly_white"
    )

    st.plotly_chart(fig5, use_container_width=True)

with c6:
    fig6 = px.bar(
        products.sort_values("Units"),
        x="Units",
        y="Product Name",
        orientation="h",
        color="Units",
        title="Product-wise Units Sold",
        color_continuous_scale="Teal"
    )

    fig6.update_layout(
        height=350,
        template="plotly_white"
    )

    st.plotly_chart(fig6, use_container_width=True)

# =====================================================
# 11. DIVISION ANALYSIS
# =====================================================

st.markdown("## 🏢 Division-wise Sales Distribution")

st.markdown("""
<div class="chart-note">
This section shows how total sales are distributed across business
divisions and highlights the relative contribution of each division.
</div>
""", unsafe_allow_html=True)

c7, c8 = st.columns(2)

with c7:
    fig7 = px.pie(
        division,
        names="Division",
        values="Sales",
        hole=0.5,
        title="Sales Share by Division"
    )

    fig7.update_layout(
        height=320,
        template="plotly_white"
    )

    st.plotly_chart(fig7, use_container_width=True)

with c8:
    fig8 = px.bar(
        division,
        x="Division",
        y="Sales",
        color="Division",
        title="Division Sales Comparison"
    )

    fig8.update_layout(
        height=320,
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig8, use_container_width=True)

# =====================================================
# 12. CUSTOMER ANALYSIS
# =====================================================

st.markdown("## 👥 Customer Analysis")

st.markdown("""
<div class="chart-note">
Customer analysis identifies the ten highest-revenue customers
in the selected dataset. It can help the business understand
where its customer sales are concentrated.
</div>
""", unsafe_allow_html=True)

if "Customer ID" in data.columns:
    fig9 = px.bar(
        customers.sort_values("Sales"),
        x="Sales",
        y="Customer ID",
        orientation="h",
        color="Sales",
        title="Top 10 Customers by Sales",
        color_continuous_scale="Viridis"
    )

    fig9.update_layout(
        height=350,
        template="plotly_white"
    )

    st.plotly_chart(fig9, use_container_width=True)

# =====================================================
# 13. STATE-WISE ANALYSIS
# =====================================================

st.markdown("## 🗺️ State-wise Sales Performance")

st.markdown("""
<div class="chart-note">
This chart compares sales across states and helps identify
geographical areas with relatively higher or lower sales.
</div>
""", unsafe_allow_html=True)

if "State" in data.columns:
    fig10 = px.bar(
        states,
        x="State",
        y="Sales",
        color="Sales",
        title="Sales Across States",
        color_continuous_scale="Plasma"
    )

    fig10.update_layout(
        height=350,
        template="plotly_white",
        xaxis_tickangle=-35
    )

    st.plotly_chart(fig10, use_container_width=True)

# =====================================================
# 14. SALES AND PROFIT RELATIONSHIP
# =====================================================

st.markdown("## 🔍 Sales & Profit Relationship")

st.markdown("""
<div class="chart-note">
The scatter plot compares sales and gross profit at the record level.
It helps explore whether higher-sales records are also associated
with higher gross profit. It does not, by itself, establish causation.
</div>
""", unsafe_allow_html=True)

fig11 = px.scatter(
    data,
    x="Sales",
    y="Gross Profit",
    color="Region",
    hover_data=[
        c for c in ["Product Name", "Customer ID", "State"]
        if c in data.columns
    ],
    title="Sales vs Gross Profit",
    opacity=0.65,
    color_discrete_sequence=px.colors.qualitative.Set2
)

fig11.update_layout(
    height=350,
    template="plotly_white"
)

st.plotly_chart(fig11, use_container_width=True)

# =====================================================
# 15. COST AND SALES COMPARISON
# =====================================================

if "Cost" in data.columns:

    st.markdown("## 💵 Cost & Revenue Analysis")

    st.markdown("""
    <div class="chart-note">
    Comparing sales and cost helps examine the relationship between
    revenue generated and the recorded cost of products.
    </div>
    """, unsafe_allow_html=True)

    cost_summary = pd.DataFrame({
        "Metric": ["Sales", "Cost", "Gross Profit"],
        "Amount": [
            data["Sales"].sum(),
            data["Cost"].sum(),
            data["Gross Profit"].sum()
        ]
    })

    fig12 = px.bar(
        cost_summary,
        x="Metric",
        y="Amount",
        color="Metric",
        title="Overall Sales, Cost and Gross Profit",
        text_auto=".2s"
    )

    fig12.update_layout(
        height=300,
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig12, use_container_width=True)

# =====================================================
# 16. DATA SUMMARY
# =====================================================

st.markdown("## 📋 Statistical Data Summary")

st.markdown("""
A descriptive statistical overview of the selected numerical
variables, including their average, variation and distribution.
""")

numeric_cols = data.select_dtypes(include="number").columns.tolist()

if numeric_cols:
    st.dataframe(
        data[numeric_cols].describe().round(2),
        use_container_width=True
    )

with st.expander("View Complete Filtered Dataset"):
    st.dataframe(
        data,
        use_container_width=True,
        height=350
    )

# =====================================================
# 17. DOWNLOAD REPORT DATA
# =====================================================

st.download_button(
    label="⬇️ Download Filtered Dataset",
    data=data.to_csv(index=False).encode("utf-8"),
    file_name="Nassau_Candy_Analysis.csv",
    mime="text/csv"
)

# =====================================================
# 18. FOOTER
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:10px;">
<h3>🍬 Nassau Candy Distributor</h3>
<p>Business Intelligence & Data Analytics Dashboard</p>
<p>Developed using Python | Pandas | Streamlit | Plotly</p>
</div>
""", unsafe_allow_html=True)

