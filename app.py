
# ============================================================
# 17. ADVANCED POWER BI-STYLE VISUALIZATIONS
# ============================================================

st.header("11. Advanced Business Intelligence Visualizations")

st.markdown("""
This section presents advanced visual analytics inspired by
Microsoft Power BI. These visualizations help transform transaction
data into meaningful business intelligence.

The charts examine financial performance, customer behaviour,
product contribution, sales distribution and regional efficiency.
""")

# ------------------------------------------------------------
# A. GROSS PROFIT MARGIN GAUGE
# ------------------------------------------------------------

st.subheader("A. Gross Profit Margin Performance")

st.markdown("""
The gauge chart measures the proportion of revenue retained as
gross profit. It provides a quick visual assessment of profitability.

A higher margin indicates that a larger share of sales revenue
remains after accounting for the recorded product costs.
""")

margin = (
    filtered_df["Gross Profit"].sum()
    / filtered_df["Sales"].sum() * 100
    if filtered_df["Sales"].sum() != 0 else 0
)

fig = go.Figure(go.Indicator(
    mode="gauge+number",
    value=margin,
    number={"suffix": "%"},
    title={"text": "Gross Profit Margin"},
    gauge={
        "axis": {"range": [0, 100]},
        "bar": {"color": "#2878B5"},
        "steps": [
            {"range": [0, 25], "color": "#FADBD8"},
            {"range": [25, 50], "color": "#FDEBD0"},
            {"range": [50, 75], "color": "#FCF3CF"},
            {"range": [75, 100], "color": "#D5F5E3"}
        ]
    }
))

fig.update_layout(height=350)
st.plotly_chart(fig, use_container_width=True)

st.info(
    f"The current gross profit margin is {margin:.2f}%. "
    "This indicator summarises the relationship between gross profit "
    "and revenue for the selected transactions."
)

# ------------------------------------------------------------
# B. WATERFALL CHART
# ------------------------------------------------------------

st.subheader("B. Revenue, Cost and Profit Waterfall")

st.markdown("""
A waterfall chart illustrates how revenue is reduced by costs
to arrive at the gross profit figure.

It is useful for understanding the financial composition of
business performance.
""")

sales_value = filtered_df["Sales"].sum()
cost_value = filtered_df["Cost"].sum()
profit_value = filtered_df["Gross Profit"].sum()

fig = go.Figure(go.Waterfall(
    name="Financial Breakdown",
    orientation="v",
    measure=["relative", "relative", "total"],
    x=["Total Sales", "Total Cost", "Gross Profit"],
    y=[sales_value, -cost_value, profit_value],
    text=[
        f"${sales_value:,.0f}",
        f"-${cost_value:,.0f}",
        f"${profit_value:,.0f}"
    ],
    textposition="outside"
))

fig.update_layout(
    title="Financial Waterfall Analysis",
    yaxis_title="Amount ($)",
    height=450,
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** This visualization compares the
recorded sales, costs and gross profit. It can help management
understand how much revenue remains after product costs.

Note: The waterfall uses the reported Gross Profit column.
If Gross Profit is not calculated as Sales minus Cost in the
source data, the displayed figures may not reconcile.
""")

# ------------------------------------------------------------
# C. SALES FUNNEL
# ------------------------------------------------------------

st.subheader("C. Top Product Sales Funnel")

st.markdown("""
The funnel chart ranks the leading products by revenue.
It makes it easier to identify the products contributing
the largest monetary values to overall business performance.
""")

funnel_data = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .nlargest(10)
    .reset_index()
    .sort_values("Sales", ascending=False)
)

fig = px.funnel(
    funnel_data,
    x="Sales",
    y="Product Name",
    title="Top 10 Products by Revenue"
)

fig.update_layout(
    height=450,
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** Products appearing at the top of the
ranking generate the highest revenue. Lower-ranked products can
be investigated for demand, pricing and distribution opportunities.

This is a ranking funnel, not a conversion funnel.
""")

# ------------------------------------------------------------
# D. SUNBURST CHART
# ------------------------------------------------------------

st.subheader("D. Regional and Product Contribution")

st.markdown("""
The sunburst chart displays hierarchical business information.
It connects regional sales with individual product contributions.

The larger the segment, the greater its contribution to sales.
""")

sunburst_data = (
    filtered_df.groupby(["Region", "Product Name"])["Sales"]
    .sum()
    .reset_index()
)

fig = px.sunburst(
    sunburst_data,
    path=["Region", "Product Name"],
    values="Sales",
    title="Sales Contribution by Region and Product",
    color="Sales",
    color_continuous_scale="Blues"
)

fig.update_layout(height=550)
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** This chart reveals which products
contribute most within each region. It helps identify regional
product strengths and potential opportunities for distribution.
""")

# ------------------------------------------------------------
# E. COMBINATION CHART
# ------------------------------------------------------------

st.subheader("E. Sales and Profit Combination Chart")

st.markdown("""
A combination chart compares sales and gross profit over time.
It is particularly useful when management wants to evaluate
whether revenue growth is accompanied by profit growth.
""")

combo_data = (
    filtered_df.groupby(
        filtered_df["Order Date"].dt.to_period("M")
    )
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

combo_data["Month"] = (
    combo_data["Order Date"].dt.to_timestamp()
)

fig = go.Figure()

fig.add_trace(go.Bar(
    x=combo_data["Month"],
    y=combo_data["Sales"],
    name="Sales"
))

fig.add_trace(go.Scatter(
    x=combo_data["Month"],
    y=combo_data["Profit"],
    name="Gross Profit",
    mode="lines+markers",
    yaxis="y2"
))

fig.update_layout(
    title="Monthly Sales and Profit Combination",
    xaxis_title="Month",
    yaxis=dict(title="Sales ($)"),
    yaxis2=dict(
        title="Gross Profit ($)",
        overlaying="y",
        side="right"
    ),
    height=480,
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** Monthly sales are represented by bars,
while gross profit is represented by a line. Comparing both series
helps identify months when sales and profitability move differently.
""")

# ------------------------------------------------------------
# F. MONTHLY SALES HEATMAP
# ------------------------------------------------------------

st.subheader("F. Monthly Sales Intensity Heatmap")

st.markdown("""
A heatmap uses colour intensity to represent the magnitude of sales.
This visualization helps identify stronger and weaker months across
different years.
""")

heatmap_data = filtered_df.copy()

heatmap_data["Year"] = (
    heatmap_data["Order Date"].dt.year
)

heatmap_data["Month Number"] = (
    heatmap_data["Order Date"].dt.month
)

heatmap = heatmap_data.pivot_table(
    index="Year",
    columns="Month Number",
    values="Sales",
    aggfunc="sum",
    fill_value=0
)

month_labels = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

fig = px.imshow(
    heatmap,
    labels={
        "x": "Month",
        "y": "Year",
        "color": "Sales ($)"
    },
    x=month_labels[:len(heatmap.columns)],
    aspect="auto",
    color_continuous_scale="Blues",
    title="Yearly and Monthly Sales Heatmap"
)

fig.update_layout(height=380)
st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** Darker cells represent months with
higher sales, while lighter cells represent lower sales. The heatmap
supports the identification of seasonal patterns and changes in
monthly revenue across years.
""")

# ------------------------------------------------------------
# G. CUSTOMER SEGMENTATION
# ------------------------------------------------------------

st.subheader("G. Customer Value Segmentation")

st.markdown("""
Customer segmentation helps classify customers based on their
revenue contribution and order activity.

The scatter plot compares customer spending with purchasing
frequency. Bubble size represents gross profit contribution.
""")

customer_segment = (
    filtered_df.groupby("Customer ID")
    .agg(
        Revenue=("Sales", "sum"),
        Orders=("Order ID", "nunique"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

fig = px.scatter(
    customer_segment,
    x="Orders",
    y="Revenue",
    size="Profit",
    hover_name="Customer ID",
    color="Revenue",
    color_continuous_scale="Viridis",
    title="Customer Revenue and Order Frequency",
    size_max=45
)

fig.update_layout(
    xaxis_title="Number of Orders",
    yaxis_title="Customer Revenue ($)",
    height=480,
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** Customers with higher revenue and
more orders may represent important business relationships.
Customers with fewer orders but high revenue may also deserve
attention because of their monetary contribution.

This chart is descriptive segmentation rather than a formal
machine-learning classification.
""")

# ------------------------------------------------------------
# H. REGIONAL PROFITABILITY COMPARISON
# ------------------------------------------------------------

st.subheader("H. Regional Profitability Comparison")

st.markdown("""
This chart compares gross profit margin across regions.
It complements the regional revenue chart by highlighting
differences in profitability rather than sales volume alone.
""")

regional_profit = (
    filtered_df.groupby("Region")
    .agg(
        Sales=("Sales", "sum"),
        Profit=("Gross Profit", "sum")
    )
    .reset_index()
)

regional_profit["Margin"] = np.where(
    regional_profit["Sales"] != 0,
    regional_profit["Profit"] /
    regional_profit["Sales"] * 100,
    0
)

fig = px.bar(
    regional_profit,
    x="Region",
    y="Margin",
    color="Margin",
    text_auto=".2f",
    title="Gross Profit Margin by Region",
    color_continuous_scale="Viridis"
)

fig.update_layout(
    yaxis_title="Gross Profit Margin (%)",
    height=420,
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** A region with high revenue does not
necessarily have the highest profit margin. Comparing margins
can help identify differences in regional financial efficiency.
""")

# ------------------------------------------------------------
# I. SALES AND UNITS RELATIONSHIP
# ------------------------------------------------------------

st.subheader("I. Sales Volume and Revenue Relationship")

st.markdown("""
This bubble chart compares units sold with sales revenue at
the product level. It helps distinguish high-volume products
from products generating greater revenue per unit.
""")

fig = px.scatter(
    product,
    x="Units",
    y="Sales",
    size="Profit",
    color="Product Name",
    hover_name="Product Name",
    title="Product Sales Volume vs Revenue",
    size_max=50
)

fig.update_layout(
    xaxis_title="Units Sold",
    yaxis_title="Revenue ($)",
    height=480,
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("""
**Business interpretation:** Products with high unit sales and
high revenue are important contributors to business activity.
Products with high unit sales but comparatively lower revenue
may have different pricing characteristics.
""")

# ============================================================
# END OF ADVANCED VISUALIZATIONS
# ============================================================
