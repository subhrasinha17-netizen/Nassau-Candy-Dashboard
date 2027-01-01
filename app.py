
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Nassau Candy Sales Dashboard",
    page_icon="🍬",
    layout="wide"
)

# --------------------------------------------------
# 2. CUSTOM DESIGN
# --------------------------------------------------

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
h1 {
    color: #17365d;
}
h2, h3 {
    color: #24476b;
}
</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# 3. LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_data():
    df = pd.read_csv("Nassau Candy Distributor.csv")

    df.columns = df.columns.str.strip()

    if "Order Date" in df.columns:
        df["Order Date"] = pd.to_datetime(
            df["Order Date"],
            errors="coerce"
        )

    for col in ["Sales", "Gross Profit", "Units", "Cost"]:
        if col in df.columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

    return df


df = load_data()

# --------------------------------------------------
# 4. DASHBOARD HEADER
# --------------------------------------------------

st.title("🍬 Nassau Candy Distributor")
st.subheader("Interactive Sales & Business Performance Dashboard")

st.caption(
    "A data-driven overview of sales, profitability, "
    "products, customers and regional performance."
)

# --------------------------------------------------
# 5. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Controls")
st.sidebar.markdown("### Filter Your Data")

data = df.copy()

if "Region" in data.columns:
    region_options = sorted(data["Region"].dropna().unique())

    selected_regions = st.sidebar.multiselect(
        "Select Region",
        region_options,
        default=region_options
    )

    data = data[data["Region"].isin(selected_regions)]

if "Division" in data.columns:
    division_options = sorted(data["Division"].dropna().unique())

    selected_divisions = st.sidebar.multiselect(
        "Select Division",
        division_options,
        default=division_options
    )

    data = data[data["Division"].isin(selected_divisions)]

if "Order Date" in data.columns:
    dates = data["Order Date"].dropna()

    if not dates.empty:
        start_date = st.sidebar.date_input(
            "Start Date",
            value=dates.min().date()
        )

        end_date = st.sidebar.date_input(
            "End Date",
            value=dates.max().date()
        )

        if start_date > end_date:
            st.sidebar.error("Start date must be before end date.")
            st.stop()

        data = data[
            data["Order Date"].dt.date.between(
                start_date, end_date
            )
        ]

# --------------------------------------------------
# 6. CHECK FILTERED DATA
# --------------------------------------------------

if data.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# --------------------------------------------------
# 7. KEY PERFORMANCE INDICATORS
# --------------------------------------------------

total_sales = data["Sales"].sum() if "Sales" in data else 0
total_profit = data["Gross Profit"].sum() if "Gross Profit" in data else 0
total_units = data["Units"].sum() if "Units" in data else 0

total_orders = (
    data["Order ID"].nunique()
    if "Order ID" in data.columns else len(data)
)

st.markdown("## 📊 Business Performance Overview")

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Sales", f"${total_sales:,.2f}")
k2.metric("Gross Profit", f"${total_profit:,.2f}")
k3.metric("Units Sold", f"{total_units:,.0f}")
k4.metric("Total Orders", f"{total_orders:,}")

if total_sales:
    profit_margin = total_profit / total_sales * 100
    st.caption(f"Overall gross profit margin: {profit_margin:.2f}%")

st.divider()

# --------------------------------------------------
# 8. MONTHLY SALES AND PROFIT TREND
# --------------------------------------------------

st.markdown("## 📈 Sales & Profit Trends")

if "Order Date" in data.columns:
    monthly_data = data.dropna(subset=["Order Date"]).copy()

    monthly_data["Month"] = (
        monthly_data["Order Date"].dt.to_period("M").astype(str)
    )

    monthly_summary = (
        monthly_data.groupby("Month", as_index=False)
        .agg({
            "Sales": "sum",
            "Gross Profit": "sum"
        })
    )

    fig1 = go.Figure()

    fig1.add_trace(go.Scatter(
        x=monthly_summary["Month"],
        y=monthly_summary["Sales"],
        name="Sales",
        mode="lines+markers",
        line=dict(width=3)
    ))

    fig1.add_trace(go.Scatter(
        x=monthly_summary["Month"],
        y=monthly_summary["Gross Profit"],
        name="Gross Profit",
        mode="lines+markers",
        line=dict(width=3)
    ))

    fig1.update_layout(
        title="Monthly Sales and Gross Profit",
        xaxis_title="Month",
        yaxis_title="Amount ($)",
        template="plotly_white",
        hovermode="x unified",
        height=380
    )

    st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------------
# 9. REGIONAL AND DIVISION ANALYSIS
# --------------------------------------------------

st.markdown("## 🌍 Regional & Division Performance")

col1, col2 = st.columns(2)

with col1:
    if "Region" in data.columns:
        regional = (
            data.groupby("Region", as_index=False)["Sales"]
            .sum()
            .sort_values("Sales", ascending=False)
        )

        fig2 = px.bar(
            regional,
            x="Region",
            y="Sales",
            color="Region",
            title="Sales by Region",
            text_auto=".2s"
        )

        fig2.update_layout(
            template="plotly_white",
            showlegend=False,
            height=380
        )

        st.plotly_chart(fig2, use_container_width=True)

with col2:
    if "Division" in data.columns:
        division = (
            data.groupby("Division", as_index=False)["Sales"]
            .sum()
        )

        fig3 = px.pie(
            division,
            names="Division",
            values="Sales",
            hole=0.48,
            title="Division-wise Sales Distribution"
        )

        fig3.update_layout(
            template="plotly_white",
            height=380
        )

        st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# 10. PRODUCT PERFORMANCE
# --------------------------------------------------

st.markdown("## 🍫 Product Performance Analysis")

col3, col4 = st.columns(2)

with col3:
    if "Product Name" in data.columns:
        product_sales = (
            data.groupby("Product Name", as_index=False)["Sales"]
            .sum()
            .sort_values("Sales", ascending=True)
        )

        fig4 = px.bar(
            product_sales,
            x="Sales",
            y="Product Name",
            orientation="h",
            title="Product-wise Sales",
            color="Sales",
            color_continuous_scale="Blues"
        )

        fig4.update_layout(
            template="plotly_white",
            height=450
        )

        st.plotly_chart(fig4, use_container_width=True)

with col4:
    if "Product Name" in data.columns:
        product_units = (
            data.groupby("Product Name", as_index=False)["Units"]
            .sum()
            .sort_values("Units", ascending=False)
        )

        fig5 = px.bar(
            product_units,
            x="Product Name",
            y="Units",
            title="Units Sold by Product",
            color="Units",
            color_continuous_scale="Teal"
        )

        fig5.update_layout(
            template="plotly_white",
            height=450,
            xaxis_tickangle=-35
        )

        st.plotly_chart(fig5, use_container_width=True)

# --------------------------------------------------
# 11. CUSTOMER ANALYSIS
# --------------------------------------------------

st.markdown("## 👥 Customer Performance")

if "Customer ID" in data.columns:
    customer_sales = (
        data.groupby("Customer ID", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
        .head(10)
    )

    fig6 = px.bar(
        customer_sales,
        x="Customer ID",
        y="Sales",
        title="Top 10 Customers by Sales",
        color="Sales",
        text_auto=".2s"
    )

    fig6.update_layout(
        template="plotly_white",
        height=380
    )

    st.plotly_chart(fig6, use_container_width=True)

# --------------------------------------------------
# 12. STATE-WISE SALES
# --------------------------------------------------

st.markdown("## 🗺️ Geographic Sales Analysis")

if "State" in data.columns:
    state_sales = (
        data.groupby("State", as_index=False)["Sales"]
        .sum()
        .sort_values("Sales", ascending=False)
    )

    fig7 = px.bar(
        state_sales,
        x="State",
        y="Sales",
        title="State-wise Sales Performance",
        color="Sales",
        color_continuous_scale="Viridis"
    )

    fig7.update_layout(
        template="plotly_white",
        height=400,
        xaxis_tickangle=-45
    )

    st.plotly_chart(fig7, use_container_width=True)

# --------------------------------------------------
# 13. SALES AND PROFIT RELATIONSHIP
# --------------------------------------------------

st.markdown("## 🔍 Sales & Profitability Analysis")

fig8 = px.scatter(
    data,
    x="Sales",
    y="Gross Profit",
    color="Region" if "Region" in data.columns else None,
    hover_data=[
        c for c in ["Product Name", "Customer ID", "State"]
        if c in data.columns
    ],
    title="Relationship Between Sales and Gross Profit",
    opacity=0.65
)

fig8.update_layout(
    template="plotly_white",
    height=400
)

st.plotly_chart(fig8, use_container_width=True)

# --------------------------------------------------
# 14. SALES DATA SUMMARY
# --------------------------------------------------

st.markdown("## 📋 Sales Data Summary")

summary_columns = [
    c for c in [
        "Sales", "Gross Profit", "Units", "Cost"
    ] if c in data.columns
]

if summary_columns:
    st.dataframe(
        data[summary_columns].describe().round(2),
        use_container_width=True
    )

# --------------------------------------------------
# 15. COMPLETE DATA TABLE
# --------------------------------------------------

with st.expander("View Complete Filtered Dataset"):
    st.dataframe(
        data,
        use_container_width=True,
        height=350
    )

# --------------------------------------------------
# 16. DOWNLOAD DATA
# --------------------------------------------------

csv_data = data.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Sales Data",
    data=csv_data,
    file_name="Nassau_Candy_Sales_Analysis.csv",
    mime="text/csv"
)

# --------------------------------------------------
# 17. FOOTER
# --------------------------------------------------

st.divider()

st.markdown("""
<center>
<h4>🍬 Nassau Candy Distributor | Data Analytics Dashboard</h4>
<p>Developed using Python, Pandas, Streamlit and Plotly</p>
<p>Interactive Business Intelligence & Sales Performance Analysis</p>
</center>
""", unsafe_allow_html=True)

