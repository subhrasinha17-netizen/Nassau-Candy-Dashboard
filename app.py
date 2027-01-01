
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os
import numpy as np

# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Nassau Candy | Business Analytics Dashboard",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. DASHBOARD STYLING
# ============================================================

st.markdown("""
<style>
.main {
    background-color: #f7f8fc;
}
h1 {
    color: #183153;
    font-weight: 800;
}
h2, h3 {
    color: #24476b;
}
div[data-testid="stMetric"] {
    background-color: white;
    border: 1px solid #e5e9f0;
    padding: 15px;
    border-radius: 12px;
}
.insight {
    background-color: #eef4fb;
    padding: 13px;
    border-left: 4px solid #3973ac;
    border-radius: 7px;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. LOAD DATASET
# ============================================================

st.title("🍬 Nassau Candy Distributor")
st.subheader("Interactive Sales & Business Intelligence Dashboard")

st.markdown("""
This dashboard analyses sales performance, profitability, product
demand, regional contribution and customer purchasing behaviour.

The objective is to transform raw retail sales data into meaningful
business insights that can support strategic and operational decisions.
""")

FILE_PATH = "Nassau Candy Distributor.csv"

if not os.path.exists(FILE_PATH):
    st.error(
        "Dataset not found. Please upload Nassau Candy Distributor.csv "
        "to the same GitHub folder as app.py."
    )
    st.stop()

try:
    df = pd.read_csv(FILE_PATH)
except Exception as e:
    st.error(f"Unable to read the dataset: {e}")
    st.stop()

# Remove accidental spaces from column names
df.columns = df.columns.astype(str).str.strip()

# ============================================================
# 4. COLUMN VALIDATION AND PREPARATION
# ============================================================

# State is OPTIONAL. Its absence must not stop the dashboard.
required_columns = [
    "Order ID",
    "Order Date",
    "Customer ID",
    "Region",
    "Division",
    "Product Name",
    "Sales",
    "Units",
    "Gross Profit",
    "Cost"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(
        "Some essential columns are missing: "
        + ", ".join(missing_columns)
    )
    st.write("Columns actually found in your dataset:")
    st.write(df.columns.tolist())
    st.stop()

# Convert dates
df["Order Date"] = pd.to_datetime(
    df["Order Date"], errors="coerce"
)

if "Ship Date" in df.columns:
    df["Ship Date"] = pd.to_datetime(
        df["Ship Date"], errors="coerce"
    )

# Convert numerical columns
numeric_columns = ["Sales", "Units", "Gross Profit", "Cost"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["Order Date", "Sales"])

# Remove invalid or incomplete category values
category_columns = [
    "Region", "Division", "Product Name", "Customer ID"
]

for col in category_columns:
    df[col] = df[col].fillna("Unknown").astype(str)

# Optional state column
HAS_STATE = "State" in df.columns

if HAS_STATE:
    df["State"] = df["State"].fillna("Unknown").astype(str)

# Create additional analytical variables
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%b")
df["Quarter"] = df["Order Date"].dt.to_period("Q").astype(str)

df["Gross Profit Margin"] = np.where(
    df["Sales"] != 0,
    (df["Gross Profit"] / df["Sales"]) * 100,
    0
)

df["Average Selling Price"] = np.where(
    df["Units"] != 0,
    df["Sales"] / df["Units"],
    0
)

# ============================================================
# 5. SIDEBAR FILTERS
# ============================================================

st.sidebar.title("Dashboard Filters")

region_options = sorted(df["Region"].unique())
division_options = sorted(df["Division"].unique())
product_options = sorted(df["Product Name"].unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    region_options,
    default=region_options
)

selected_divisions = st.sidebar.multiselect(
    "Select Division",
    division_options,
    default=division_options
)

selected_products = st.sidebar.multiselect(
    "Select Product",
    product_options,
    default=product_options
)

min_date = df["Order Date"].min().date()
max_date = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

filtered_df = df[
    (df["Region"].isin(selected_regions)) &
    (df["Division"].isin(selected_divisions)) &
    (df["Product Name"].isin(selected_products))
].copy()

if len(date_range) == 2:
    filtered_df = filtered_df[
        (filtered_df["Order Date"].dt.date >= date_range[0]) &
        (filtered_df["Order Date"].dt.date <= date_range[1])
    ]

if filtered_df.empty:
    st.warning("No data available for the selected filters.")
    st.stop()

st.sidebar.success(
    f"{len(filtered_df):,} records selected"
)

# ============================================================
# 6. EXECUTIVE BUSINESS PERFORMANCE KPIs
# ============================================================

st.header("1. Executive Business Performance")

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Gross Profit"].sum()
total_units = filtered_df["Units"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales else 0
)

average_order_value = (
    total_sales / total_orders
    if total_orders else 0
)

k1, k2, k3, k4 = st.columns(4)

k1.metric("Total Revenue", f"${total_sales:,.2f}")
k2.metric("Gross Profit", f"${total_profit:,.2f}")
k3.metric("Units Sold", f"{total_units:,.0f}")
k4.metric("Total Orders", f"{total_orders:,}")

k5, k6, k7 = st.columns(3)

k5.metric("Unique Customers", f"{total_customers:,}")
k6.metric("Profit Margin", f"{profit_margin:.2f}%")
k7.metric("Average Order Value", f"${average_order_value:,.2f}")

st.markdown("""
<div class="insight">
<b>Business Interpretation:</b><br>
These indicators provide an overall picture of business performance.
Revenue measures the scale of sales activity, gross profit measures
the amount retained after product costs, and profit margin indicates
the profitability of the sales generated. Average Order Value helps
evaluate the monetary value of a typical order.
</div>
""", unsafe_allow_html=True)

# ============================================================
# 7. MONTHLY SALES AND PROFIT ANALYSIS
# ============================================================

st.header("2. Time-Based Sales Analysis")

monthly = (
    filtered_df.groupby(
        filtered_df["Order Date"].dt.to_period("M")
    )
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

monthly["Month"] = monthly["Order Date"].dt.to_timestamp()

fig = go.Figure()

fig.add_trace(go.Scatter(
    x=monthly["Month"],
    y=monthly["Sales"],
    name="Sales",
    mode="lines+markers"
))

fig.add_trace(go.Scatter(
    x=monthly["Month"],
    y=monthly["Profit"],
    name="Gross Profit",
    mode="lines+markers"
))

fig.update_layout(
    title="Monthly Sales and Gross Profit Trend",
    xaxis_title="Month",
    yaxis_title="Amount ($)",
    height=420,
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** The monthly trend helps identify changes in sales
and profitability over time. Periods of increasing revenue indicate
stronger sales activity, while differences between the sales and
profit lines help reveal changes in profitability.
""")

# ============================================================
# 8. QUARTERLY SALES ANALYSIS
# ============================================================

quarterly = (
    filtered_df.groupby("Quarter")["Sales"]
    .sum()
    .reset_index()
)

fig = px.bar(
    quarterly,
    x="Quarter",
    y="Sales",
    text_auto=".2s",
    title="Quarterly Revenue Performance",
    color="Sales",
    color_continuous_scale="Blues"
)

fig.update_layout(
    height=380,
    template="plotly_white",
    showlegend=False
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** Quarterly comparisons help evaluate the consistency
of revenue generation and identify stronger or weaker business periods.
""")

# ============================================================
# 9. REGIONAL SALES ANALYSIS
# ============================================================

st.header("3. Regional Performance Analysis")

regional = (
    filtered_df.groupby("Region")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum"),
        Orders=("Order ID", "nunique"),
        Units=("Units", "sum")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig = px.bar(
        regional.sort_values("Sales", ascending=True),
        x="Sales",
        y="Region",
        orientation="h",
        title="Revenue by Region",
        text_auto=".2s",
        color="Sales",
        color_continuous_scale="Blues"
    )
    fig.update_layout(height=400, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.pie(
        regional,
        names="Region",
        values="Sales",
        hole=0.48,
        title="Regional Revenue Contribution"
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

col3, col4 = st.columns(2)

with col3:
    fig = px.bar(
        regional,
        x="Region",
        y="Profit",
        title="Gross Profit by Region",
        text_auto=".2s",
        color="Profit"
    )
    fig.update_layout(height=380, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

with col4:
    fig = px.bar(
        regional,
        x="Region",
        y="Orders",
        title="Number of Orders by Region",
        text_auto=True,
        color="Orders"
    )
    fig.update_layout(height=380, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** Regional analysis identifies geographical
differences in sales, profit and order volume. Management can use
these findings to evaluate regional performance, allocate resources
and investigate areas with weaker commercial results.
""")

# ============================================================
# 10. PRODUCT PERFORMANCE ANALYSIS
# ============================================================

st.header("4. Product-Level Sales Analysis")

product = (
    filtered_df.groupby("Product Name")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum"),
        Units=("Units", "sum")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    top_products = product.nlargest(10, "Sales")

    fig = px.bar(
        top_products.sort_values("Sales"),
        x="Sales",
        y="Product Name",
        orientation="h",
        title="Top 10 Products by Revenue",
        text_auto=".2s",
        color="Sales"
    )
    fig.update_layout(height=450, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    profitable_products = product.nlargest(10, "Profit")

    fig = px.bar(
        profitable_products.sort_values("Profit"),
        x="Profit",
        y="Product Name",
        orientation="h",
        title="Top 10 Products by Gross Profit",
        text_auto=".2s",
        color="Profit"
    )
    fig.update_layout(height=450, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

fig = px.treemap(
    product,
    path=["Product Name"],
    values="Sales",
    color="Profit",
    title="Product Revenue and Profitability Treemap",
    color_continuous_scale="Blues"
)

fig.update_layout(height=480)
st.plotly_chart(fig, use_container_width=True)

fig = px.scatter(
    product,
    x="Units",
    y="Sales",
    size="Profit",
    color="Product Name",
    hover_name="Product Name",
    title="Product Units Sold vs Revenue",
    size_max=55
)

fig.update_layout(height=450, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** Product analysis identifies the products generating
the highest revenue and gross profit. Comparing units sold with sales
helps evaluate product demand and average selling value. The treemap
provides a visual comparison of the relative contribution of products.
""")

# ============================================================
# 11. DIVISION-WISE ANALYSIS
# ============================================================

st.header("5. Division-Wise Performance")

division = (
    filtered_df.groupby("Division")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

col1, col2 = st.columns(2)

with col1:
    fig = px.pie(
        division,
        names="Division",
        values="Sales",
        hole=0.5,
        title="Revenue Share by Division"
    )
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.bar(
        division,
        x="Division",
        y=["Sales", "Profit"],
        barmode="group",
        title="Sales vs Gross Profit by Division"
    )
    fig.update_layout(height=400, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** Division-level analysis reveals how different
business divisions contribute to revenue and gross profit. It helps
management compare the financial contribution of each division.
""")

# ============================================================
# 12. CUSTOMER ANALYSIS
# ============================================================

st.header("6. Customer Behaviour Analysis")

customer = (
    filtered_df.groupby("Customer ID")
    .agg(
        Sales=("Sales", "sum"),
        Orders=("Order ID", "nunique"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

top_customers = customer.nlargest(10, "Sales")

fig = px.bar(
    top_customers.sort_values("Sales"),
    x="Sales",
    y="Customer ID",
    orientation="h",
    title="Top 10 Customers by Revenue",
    text_auto=".2s",
    color="Sales"
)

fig.update_layout(height=450, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

fig = px.scatter(
    customer,
    x="Orders",
    y="Sales",
    size="Profit",
    hover_name="Customer ID",
    title="Customer Orders vs Revenue",
    size_max=40
)

fig.update_layout(height=430, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** Customer analysis identifies high-value customers
and examines the relationship between order frequency and revenue.
This information can support customer retention, targeted marketing
and relationship management strategies.
""")

# ============================================================
# 13. STATE-LEVEL ANALYSIS (OPTIONAL)
# ============================================================

st.header("7. State-Level Performance")

if HAS_STATE:

    state = (
        filtered_df.groupby("State")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Gross Profit", "sum")
        )
        .reset_index()
    )

    top_states = state.nlargest(10, "Sales")

    fig = px.bar(
        top_states.sort_values("Sales"),
        x="Sales",
        y="State",
        orientation="h",
        title="Top 10 States by Revenue",
        text_auto=".2s",
        color="Sales"
    )

    fig.update_layout(height=450, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("""
    **Interpretation:** State-level analysis compares the contribution
    of different states and helps identify geographical sales
    concentrations.
    """)

else:
    st.info(
        "State-level analysis is unavailable because the CSV does not "
        "contain a State column. All other dashboard sections remain active."
    )

# ============================================================
# 14. FINANCIAL ANALYSIS
# ============================================================

st.header("8. Financial Performance Analysis")

financial = pd.DataFrame({
    "Financial Metric": ["Sales", "Cost", "Gross Profit"],
    "Amount": [
        filtered_df["Sales"].sum(),
        filtered_df["Cost"].sum(),
        filtered_df["Gross Profit"].sum()
    ]
})

fig = px.bar(
    financial,
    x="Financial Metric",
    y="Amount",
    color="Financial Metric",
    text_auto=".2s",
    title="Overall Financial Breakdown"
)

fig.update_layout(height=400, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

fig = px.scatter(
    filtered_df,
    x="Sales",
    y="Gross Profit",
    color="Region",
    title="Relationship Between Sales and Gross Profit",
    opacity=0.65
)

fig.update_layout(height=430, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** Financial analysis examines the relationship
between sales, cost and gross profit. A positive relationship between
sales and profit suggests that higher sales are generally associated
with greater profit, although the strength of that relationship can
vary across transactions.
""")

# ============================================================
# 15. SALES DISTRIBUTION ANALYSIS
# ============================================================

st.header("9. Sales Distribution and Variability")

col1, col2 = st.columns(2)

with col1:
    fig = px.histogram(
        filtered_df,
        x="Sales",
        nbins=30,
        title="Distribution of Transaction Sales",
        color_discrete_sequence=["#3973ac"]
    )
    fig.update_layout(height=420, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fig = px.box(
        filtered_df,
        x="Region",
        y="Sales",
        color="Region",
        title="Sales Distribution Across Regions"
    )
    fig.update_layout(height=420, template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** The histogram shows how transaction values are
distributed, while the box plot compares the spread of sales across
regions. These visualizations help identify variation, unusually
large transactions and differences in transaction patterns.
""")

# ============================================================
# 16. CORRELATION ANALYSIS
# ============================================================

st.header("10. Statistical Relationship Analysis")

correlation_columns = [
    "Sales", "Gross Profit", "Cost", "Units"
]

correlation_matrix = filtered_df[
    correlation_columns
].corr()

fig = px.imshow(
    correlation_matrix,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title="Correlation Matrix of Financial and Sales Variables"
)

fig.update_layout(height=450)
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Interpretation:** Correlation measures the strength and direction
of linear association between numerical variables. Values closer to
+1 indicate stronger positive association, values closer to -1
indicate stronger negative association, and values near zero indicate
weaker linear association. Correlation does not establish causation.
""")

# ============================================================
# 17. AUTOMATED BUSINESS SUMMARY
# ============================================================

st.header("11. Automated Business Insights")

best_region = regional.loc[
    regional["Sales"].idxmax(), "Region"
]

best_product = product.loc[
    product["Sales"].idxmax(), "Product Name"
]

best_division = division.loc[
    division["Sales"].idxmax(), "Division"
]

st.markdown(f"""
### Key Business Findings

1. **Revenue Performance:** Total revenue generated is
   ${total_sales:,.2f}.

2. **Profitability:** Total gross profit is
   ${total_profit:,.2f}, with a gross profit margin of
   {profit_margin:.2f}%.

3. **Regional Performance:** {best_region} is the highest
   revenue-generating region in the selected data.

4. **Product Performance:** {best_product} is the leading
   product in terms of revenue.

5. **Division Performance:** {best_division} is the leading
   division by revenue.

6. **Customer Performance:** The dashboard tracks
   {total_customers:,} unique customers and
   {total_orders:,} distinct orders.
""")

st.markdown("""
### Strategic Recommendations

- Strengthen the sales strategies of high-performing regions.
- Examine the reasons behind lower-performing regional markets.
- Monitor product-level profitability alongside revenue.
- Develop customer retention strategies for high-value customers.
- Track profit margins to support better pricing and cost decisions.
- Use monthly and quarterly trends for operational planning.

These recommendations are analytical suggestions based on the
selected dataset, not evidence of causal relationships.
""")

# ============================================================
# 18. FILTERED DATASET AND DOWNLOAD
# ============================================================

st.header("12. Detailed Transaction Dataset")

st.markdown("""
The table below displays the records corresponding to the selected
dashboard filters. Users can inspect the underlying transactions
and download the filtered dataset for further analysis.
""")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv_data,
    file_name="Nassau_Candy_Filtered_Data.csv",
    mime="text/csv"
)

# ============================================================
# 19. DASHBOARD FOOTER
# ============================================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px;">
<h3>🍬 Nassau Candy Business Intelligence Dashboard</h3>
<p>Developed using Python, Pandas, Plotly and Streamlit.</p>
<p>Interactive Data Analytics | Sales Performance | Business Insights</p>
</div>
""", unsafe_allow_html=True)

