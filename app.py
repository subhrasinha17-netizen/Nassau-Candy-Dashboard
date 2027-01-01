
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

file_path = "Nassau Candy Distributor.csv"

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
else:
    st.error("Dataset not found. Please check the CSV filename and location.")
    st.stop()
# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Nassau Candy | Advanced Analytics",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. DASHBOARD DESIGN
# =========================================================

st.markdown("""
<style>
.block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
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
    background: linear-gradient(135deg,#EAF3FC,#FFFFFF);
    border: 1px solid #D5E3F0;
    border-radius: 12px;
    padding: 14px;
}
[data-testid="stMetricValue"] {
    color: #17365D;
}
.insight {
    background: #EEF4FA;
    border-left: 5px solid #2878B5;
    padding: 13px;
    border-radius: 7px;
    margin-bottom: 15px;
    color: #263B50;
}
</style>
""", unsafe_allow_html=True)

# =========================================================
# 3. LOAD DATA
# =========================================================

@st.cache_data
def load_data():
    df = pd.read_csv("Nassau Candy Distributor.csv")
    df.columns = df.columns.str.strip()

    required = [
        "Order ID", "Order Date", "Customer ID",
        "State", "Region", "Division",
        "Product Name", "Sales", "Units",
        "Gross Profit", "Cost"
    ]

    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(
            "Required columns missing: " + ", ".join(missing)
        )

    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )

    for col in ["Sales", "Units", "Gross Profit", "Cost"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["Sales", "Order Date"])

    return df


try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()

# =========================================================
# 4. HEADER
# =========================================================

st.title("🍬 NASSAU CANDY DISTRIBUTOR")
st.subheader("Advanced Business Intelligence & Data Analytics")

st.markdown("""
This interactive dashboard provides a comprehensive examination of
sales performance, profitability, customer activity, product demand
and geographical business distribution.

It transforms transaction-level information into graphical insights
that can support business monitoring, performance evaluation and
data-driven decision-making.
""")

st.divider()

# =========================================================
# 5. FILTERS
# =========================================================

st.sidebar.title("🎛️ Analytics Control Panel")
st.sidebar.write("Customise your analysis using the filters below.")

regions = sorted(df["Region"].dropna().unique().tolist())
divisions = sorted(df["Division"].dropna().unique().tolist())
products_list = sorted(df["Product Name"].dropna().unique().tolist())

selected_regions = st.sidebar.multiselect(
    "Geographical Region",
    regions,
    default=regions
)

selected_divisions = st.sidebar.multiselect(
    "Business Division",
    divisions,
    default=divisions
)

selected_products = st.sidebar.multiselect(
    "Products",
    products_list,
    default=products_list
)

data = df[
    df["Region"].isin(selected_regions)
    & df["Division"].isin(selected_divisions)
    & df["Product Name"].isin(selected_products)
].copy()

date_values = data["Order Date"].dropna()

if not date_values.empty:
    date_range = st.sidebar.date_input(
        "Order Date Range",
        value=(
            date_values.min().date(),
            date_values.max().date()
        )
    )

    if len(date_range) == 2:
        start_date, end_date = date_range

        if start_date > end_date:
            st.sidebar.error("Invalid date range.")
            st.stop()

        data = data[
            data["Order Date"].dt.date.between(
                start_date, end_date
            )
        ]

if data.empty:
    st.warning("No records available for the selected filters.")
    st.stop()

# =========================================================
# 6. EXECUTIVE KPI DASHBOARD
# =========================================================

sales = data["Sales"].sum()
profit = data["Gross Profit"].sum()
units = data["Units"].sum()
orders = data["Order ID"].nunique()
customers_count = data["Customer ID"].nunique()
margin = profit / sales * 100 if sales else 0
aov = sales / orders if orders else 0

st.header("01 | Executive Business Performance")

st.markdown("""
The executive overview presents the most important business
performance indicators. These figures summarise the scale of sales
activity, profitability, customer reach and product movement.

The metrics are calculated from the currently selected dataset,
so changing the filters updates the entire dashboard.
""")

a, b, c, d = st.columns(4)

a.metric("Total Revenue", f"${sales:,.2f}")
b.metric("Gross Profit", f"${profit:,.2f}")
c.metric("Units Sold", f"{units:,.0f}")
d.metric("Total Orders", f"{orders:,}")

a, b, c = st.columns(3)

a.metric("Unique Customers", f"{customers_count:,}")
b.metric("Gross Profit Margin", f"{margin:.2f}%")
c.metric("Average Order Value", f"${aov:,.2f}")

st.markdown("""
<div class="insight">
<b>Business interpretation:</b> Revenue measures the overall sales
generated, while gross profit indicates the amount remaining after
recorded product costs. Profit margin expresses gross profit as a
percentage of sales. Average order value measures revenue per
distinct order. These indicators should be interpreted together
rather than independently.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 7. TIME SERIES ANALYSIS
# =========================================================

st.header("02 | Time-Series & Growth Analysis")

st.markdown("""
Time-series analysis examines how business performance changes
over time. It can reveal recurring patterns, stronger trading
periods and changes in sales activity. Monthly, quarterly and
annual summaries provide different levels of detail.
""")

monthly = data.copy()
monthly["Month"] = monthly["Order Date"].dt.to_period("M").astype(str)
monthly["Quarter"] = (
    monthly["Order Date"].dt.to_period("Q").astype(str)
)
monthly["Year"] = monthly["Order Date"].dt.year

monthly_summary = (
    monthly.groupby("Month", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum"),
        Units=("Units", "sum")
    )
)

quarterly_summary = (
    monthly.groupby("Quarter", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
)

yearly_summary = (
    monthly.groupby("Year", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
)

c1, c2 = st.columns(2)

with c1:
    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=monthly_summary["Month"],
        y=monthly_summary["Sales"],
        mode="lines+markers",
        name="Sales",
        line=dict(color="#1677C8", width=3)
    ))

    fig.add_trace(go.Scatter(
        x=monthly_summary["Month"],
        y=monthly_summary["Profit"],
        mode="lines+markers",
        name="Gross Profit",
        line=dict(color="#E28A35", width=3)
    ))

    fig.update_layout(
        title="Monthly Revenue and Profit Trend",
        template="plotly_white",
        height=340,
        hovermode="x unified"
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        quarterly_summary,
        x="Quarter",
        y="Sales",
        color="Profit",
        title="Quarterly Sales Performance",
        color_continuous_scale="Blues",
        text_auto=".2s"
    )

    fig.update_layout(
        template="plotly_white",
        height=340
    )

    st.plotly_chart(fig, use_container_width=True)

c1, c2 = st.columns(2)

with c1:
    fig = px.area(
        monthly_summary,
        x="Month",
        y="Units",
        title="Monthly Product Volume",
        color_discrete_sequence=["#16A085"]
    )

    fig.update_layout(
        template="plotly_white",
        height=320
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        yearly_summary,
        x="Year",
        y=["Sales", "Profit"],
        barmode="group",
        title="Annual Sales and Profit Comparison",
        color_discrete_sequence=["#2878B5", "#F39C55"]
    )

    fig.update_layout(
        template="plotly_white",
        height=320,
        legend_title_text=""
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> The monthly line chart helps compare
revenue and profit movements. Quarterly aggregation smooths out
month-to-month variation, while the annual comparison provides a
broader view of business performance. The units chart adds a
volume-based perspective to the revenue analysis.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 8. REGIONAL ANALYSIS
# =========================================================

st.header("03 | Geographical & Regional Analytics")

st.markdown("""
Regional analysis evaluates how sales and profitability are
distributed across the business's geographical markets. Comparing
revenue, profit and order volume helps identify differences in
regional performance and market contribution.
""")

regional = (
    data.groupby("Region", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum"),
        Units=("Units", "sum"),
        Orders=("Order ID", "nunique")
    )
)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        regional,
        x="Region",
        y="Sales",
        color="Region",
        title="Regional Revenue Comparison",
        text_auto=".2s"
    )

    fig.update_layout(
        template="plotly_white",
        height=340,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        regional,
        x="Region",
        y="Profit",
        color="Region",
        title="Regional Gross Profit",
        text_auto=".2s"
    )

    fig.update_layout(
        template="plotly_white",
        height=340,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

c1, c2 = st.columns(2)

with c1:
    fig = px.pie(
        regional,
        names="Region",
        values="Sales",
        hole=0.48,
        title="Regional Revenue Contribution"
    )

    fig.update_layout(
        template="plotly_white",
        height=340
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        regional,
        x="Region",
        y="Orders",
        color="Orders",
        title="Number of Orders by Region",
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        template="plotly_white",
        height=340
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> A region with high revenue does
not necessarily have the highest profit. Comparing the two measures
helps distinguish sales scale from profitability. Order counts
provide further context about the volume of business activity
taking place in each region.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 9. PRODUCT ANALYSIS
# =========================================================

st.header("04 | Product Performance & Portfolio Analytics")

st.markdown("""
Product analysis examines the contribution of individual products
to total revenue, gross profit and units sold. It helps identify
high-revenue products, products with stronger profit contributions
and differences between sales value and sales volume.
""")

product = (
    data.groupby("Product Name", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum"),
        Units=("Units", "sum")
    )
)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        product.sort_values("Sales"),
        x="Sales",
        y="Product Name",
        orientation="h",
        color="Sales",
        title="Product-wise Revenue",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        product.sort_values("Profit"),
        x="Profit",
        y="Product Name",
        orientation="h",
        color="Profit",
        title="Product-wise Gross Profit",
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

c1, c2 = st.columns(2)

with c1:
    fig = px.treemap(
        product,
        path=["Product Name"],
        values="Sales",
        title="Product Revenue Composition",
        color="Sales",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        template="plotly_white",
        height=360
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.scatter(
        product,
        x="Units",
        y="Sales",
        size="Profit",
        color="Product Name",
        hover_name="Product Name",
        title="Product Volume vs Revenue",
        size_max=45
    )

    fig.update_layout(
        template="plotly_white",
        height=360
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> The revenue and profit rankings
show whether a product's sales contribution is matched by its
profit contribution. The treemap visualises the relative size of
product revenue, while the bubble chart compares units sold with
revenue. Bubble size represents gross profit.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 10. DIVISION ANALYSIS
# =========================================================

st.header("05 | Division-wise Business Analysis")

st.markdown("""
Division-level analysis compares the contribution of different
business divisions. The charts provide both a proportional view
of sales and a direct comparison of division-level revenue and
gross profit.
""")

division = (
    data.groupby("Division", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum"),
        Units=("Units", "sum")
    )
)

c1, c2 = st.columns(2)

with c1:
    fig = px.pie(
        division,
        names="Division",
        values="Sales",
        hole=0.55,
        title="Division Revenue Share"
    )

    fig.update_layout(
        template="plotly_white",
        height=360
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        division,
        x="Division",
        y=["Sales", "Profit"],
        barmode="group",
        title="Division Revenue and Profit",
        color_discrete_sequence=["#2878B5", "#E28A35"]
    )

    fig.update_layout(
        template="plotly_white",
        height=360,
        legend_title_text=""
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> The pie chart indicates the
relative revenue contribution of each division. The grouped bar
chart allows direct comparison of sales and gross profit across
divisions. This provides a clearer understanding of how each
division contributes to overall business performance.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 11. CUSTOMER ANALYSIS
# =========================================================

st.header("06 | Customer Behaviour & Revenue Concentration")

st.markdown("""
Customer analytics identifies customers generating the highest
sales and examines the distribution of revenue across the customer
base. This analysis can help understand customer concentration
and the relative importance of major customers.
""")

customer = (
    data.groupby("Customer ID", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Orders=("Order ID", "nunique")
    )
    .sort_values("Sales", ascending=False)
)

top10 = customer.head(10)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        top10.sort_values("Sales"),
        x="Sales",
        y="Customer ID",
        orientation="h",
        title="Top 10 Customers by Revenue",
        color="Sales",
        color_continuous_scale="Viridis"
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.scatter(
        customer,
        x="Orders",
        y="Sales",
        size="Sales",
        color="Sales",
        title="Customer Orders vs Revenue",
        hover_name="Customer ID",
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        template="plotly_white",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> The top-customer chart highlights
the highest revenue-generating customers. The scatter plot compares
customer order frequency with revenue contribution. A customer
with many orders may not necessarily generate the highest revenue,
so both dimensions are useful.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 12. STATE-WISE ANALYSIS
# =========================================================

st.header("07 | State-wise Geographical Distribution")

st.markdown("""
State-level analysis provides a more detailed geographical
perspective than the regional comparison. It helps identify
which states account for larger sales contributions and how
revenue is distributed across locations.
""")

state = (
    data.groupby("State", as_index=False)
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .sort_values("Sales", ascending=False)
)

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        state.sort_values("Sales"),
        x="Sales",
        y="State",
        orientation="h",
        color="Sales",
        title="State-wise Sales Ranking",
        color_continuous_scale="Blues"
    )

    fig.update_layout(
        template="plotly_white",
        height=440
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.bar(
        state.sort_values("Profit"),
        x="Profit",
        y="State",
        orientation="h",
        color="Profit",
        title="State-wise Gross Profit",
        color_continuous_scale="Teal"
    )

    fig.update_layout(
        template="plotly_white",
        height=440
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> Comparing state-wise revenue and
profit helps identify differences in the geographical distribution
of business activity. These charts can support market comparisons,
although they do not explain the underlying causes of regional
differences.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 13. FINANCIAL ANALYSIS
# =========================================================

st.header("08 | Financial Performance & Cost Analysis")

st.markdown("""
Financial analysis examines the relationship between revenue,
recorded cost and gross profit. It helps assess the financial
structure of sales and understand how profitability varies
across individual transaction records.
""")

financial = pd.DataFrame({
    "Financial Measure": ["Sales", "Cost", "Gross Profit"],
    "Amount": [
        data["Sales"].sum(),
        data["Cost"].sum(),
        data["Gross Profit"].sum()
    ]
})

c1, c2 = st.columns(2)

with c1:
    fig = px.bar(
        financial,
        x="Financial Measure",
        y="Amount",
        color="Financial Measure",
        title="Revenue, Cost and Gross Profit",
        text_auto=".2s"
    )

    fig.update_layout(
        template="plotly_white",
        height=350,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.scatter(
        data,
        x="Sales",
        y="Gross Profit",
        color="Region",
        hover_data=["Product Name"],
        title="Sales and Gross Profit Relationship",
        opacity=0.65
    )

    fig.update_layout(
        template="plotly_white",
        height=350
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> The financial comparison provides
an aggregate view of revenue, cost and gross profit. The scatter
plot explores the relationship between sales and profit across
records. A positive association may indicate that higher-revenue
records also tend to generate higher gross profit, but this should
be assessed from the actual data.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 14. DISTRIBUTION ANALYSIS
# =========================================================

st.header("09 | Sales Distribution & Transaction Analysis")

st.markdown("""
Distribution analysis examines how individual transaction values
are spread across the dataset. It can reveal the concentration of
sales values, typical transaction sizes and unusually high or
low observations.
""")

c1, c2 = st.columns(2)

with c1:
    fig = px.histogram(
        data,
        x="Sales",
        nbins=30,
        title="Distribution of Transaction Sales",
        color_discrete_sequence=["#2878B5"]
    )

    fig.update_layout(
        template="plotly_white",
        height=350
    )

    st.plotly_chart(fig, use_container_width=True)

with c2:
    fig = px.box(
        data,
        x="Region",
        y="Sales",
        color="Region",
        title="Sales Distribution Across Regions",
        points="outliers"
    )

    fig.update_layout(
        template="plotly_white",
        height=350,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

st.markdown("""
<div class="insight">
<b>Analytical interpretation:</b> The histogram shows the frequency
of transaction values within different sales ranges. The box plot
compares the median, spread and potential outliers of sales across
regions. These visualisations help identify variation that may not
be apparent from total sales figures alone.
</div>
""", unsafe_allow_html=True)

st.divider()

# =========================================================
# 15. CORRELATION ANALYSIS
# =========================================================

st.header("10 | Statistical Relationship Analysis")

st.markdown("""
Correlation analysis examines the strength and direction of
linear relationships between numerical variables. It can help
explore how sales, cost, units and gross profit move together.

Correlation does not establish causation.
""")

numeric = data.select_dtypes(include="number").copy()

if len(numeric.columns) >= 2:
    corr = numeric.corr()

    fig = px.imshow(
        corr,
        text_auto=".2f",
        color_continuous_scale="RdBu_r",
        zmin=-1,
        zmax=1,
        title="Correlation Matrix of Numerical Variables"
    )

    fig.update_layout(
        template="plotly_white",
        height=500
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("Not enough numerical variables for correlation analysis.")

st.divider()

# =========================================================
# 16. BUSINESS INSIGHTS
# =========================================================

st.header("11 | Automated Business Performance Summary")

st.markdown("""
This section provides descriptive observations calculated from
the filtered data. These statements summarise the largest sales
contributors and the overall financial position.
""")

best_region = regional.loc[regional["Sales"].idxmax()]
best_product = product.loc[product["Sales"].idxmax()]
best_division = division.loc[division["Sales"].idxmax()]
best_customer = customer.iloc[0]

st.markdown(f"""
### Key observations

1. **Regional performance:** {best_region['Region']} records the
   highest total sales among the selected regions, with
   **${best_region['Sales']:,.2f}** in revenue.

2. **Product contribution:** {best_product['Product Name']} is the
   highest-revenue product in the selected data, generating
   **${best_product['Sales']:,.2f}**.

3. **Division contribution:** {best_division['Division']} has the
   highest sales contribution among the selected divisions.

4. **Customer contribution:** Customer {best_customer['Customer ID']}
   is the highest-revenue customer in the selected data.

5. **Profitability:** The overall gross profit margin is
   **{margin:.2f}%**.
""")

st.info(
    "These are descriptive findings from the filtered dataset, "
    "not forecasts or causal conclusions."
)

st.divider()

# =========================================================
# 17. DATA TABLE AND DOWNLOAD
# =========================================================

st.header("12 | Dataset Exploration & Export")

st.markdown("""
Use this section to inspect the transaction-level records behind
the charts. The filtered dataset can also be exported for further
analysis in Excel, Python or other analytical tools.
""")

with st.expander("View Complete Filtered Dataset"):
    st.dataframe(
        data,
        use_container_width=True,
        height=400
    )

st.download_button(
    "⬇️ Download Filtered Dataset",
    data=data.to_csv(index=False).encode("utf-8"),
    file_name="Nassau_Candy_Analytics.csv",
    mime="text/csv"
)

# =========================================================
# 18. FOOTER
# =========================================================

st.divider()

st.markdown("""
<div style="text-align:center;padding:20px;">
<h3>🍬 Nassau Candy Distributor</h3>
<p>Advanced Business Intelligence & Data Analytics</p>
<p>Developed using Python | Pandas | Streamlit | Plotly</p>
<p>Interactive Visualisation | Statistical Analysis | Business Insights</p>
</div>
""", unsafe_allow_html=True)


