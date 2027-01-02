import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from style import apply_custom_style
from explanations import (
    apply_explanation_style,
    display_explanation
)
# PAGE CONFIGURATION
st.set_page_config(
    page_title="Nassau Candy Business Dashboard",
    page_icon="🍬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# APPLY CUSTOM DESIGN
apply_custom_style()

# APPLY NEON EXPLANATION DESIGN
apply_explanation_style()

st.title("🍬 Nassau Candy Distributor")
st.subheader("Sales, Profitability & Business Intelligence Dashboard")

st.markdown("""
Explore sales performance, product contribution, customer behaviour,
regional patterns and financial outcomes using interactive charts.
""")

# --------------------------------------------------
# 2. LOAD DATASET
# --------------------------------------------------

@st.cache_data
def load_csv(source):
    data = pd.read_csv(source)
    data.columns = data.columns.astype(str).str.strip()

    data["Order Date"] = pd.to_datetime(
        data["Order Date"], dayfirst=True, errors="coerce"
    )

    if "Ship Date" in data.columns:
        data["Ship Date"] = pd.to_datetime(
            data["Ship Date"], dayfirst=True, errors="coerce"
        )

    for col in ["Sales", "Units", "Gross Profit", "Cost"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    return data


file_name = "Nassau Candy Distributor.csv"

uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV dataset",
    type=["csv"]
)

if uploaded_file is not None:
    df = load_csv(uploaded_file)
elif Path(file_name).exists():
    df = load_csv(file_name)
else:
    st.error(
        f"Please upload {file_name} or place it beside app.py."
    )
    st.stop()

# --------------------------------------------------
# 3. DATA CLEANING
# --------------------------------------------------

required_columns = [
    "Order ID", "Order Date", "Customer ID", "Region",
    "Division", "Product Name", "Sales", "Units",
    "Gross Profit", "Cost"
]

missing = [c for c in required_columns if c not in df.columns]

if missing:
    st.error("Missing columns: " + ", ".join(missing))
    st.stop()

df = df.dropna(subset=["Order Date", "Sales"]).copy()

for col in ["Region", "Division", "Product Name", "Customer ID"]:
    df[col] = df[col].fillna("Unknown").astype(str)

df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month
df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)
df["Quarter"] = df["Order Date"].dt.to_period("Q").astype(str)

df["Margin"] = np.where(
    df["Sales"] != 0,
    df["Gross Profit"] / df["Sales"] * 100,
    0
)

# --------------------------------------------------
# 4. SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.header("Dashboard Filters")

regions = sorted(df["Region"].unique())
divisions = sorted(df["Division"].unique())
products = sorted(df["Product Name"].unique())

selected_regions = st.sidebar.multiselect(
    "Select Region", regions, default=regions
)

selected_divisions = st.sidebar.multiselect(
    "Select Division", divisions, default=divisions
)

selected_products = st.sidebar.multiselect(
    "Select Product", products, default=products
)

date_min = df["Order Date"].min().date()
date_max = df["Order Date"].max().date()

date_range = st.sidebar.date_input(
    "Select Order Date Range",
    value=(date_min, date_max),
    min_value=date_min,
    max_value=date_max
)

filtered = df[
    df["Region"].isin(selected_regions)
    & df["Division"].isin(selected_divisions)
    & df["Product Name"].isin(selected_products)
].copy()

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    filtered = filtered[
        filtered["Order Date"].dt.date.between(
            date_range[0], date_range[1]
        )
    ]

if filtered.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# --------------------------------------------------
# 5. KPI CALCULATIONS
# --------------------------------------------------

sales = filtered["Sales"].sum()
profit = filtered["Gross Profit"].sum()
cost = filtered["Cost"].sum()
units = filtered["Units"].sum()

orders = filtered["Order ID"].nunique()
customers = filtered["Customer ID"].nunique()

margin = profit / sales * 100 if sales else 0
average_order_value = sales / orders if orders else 0

# --------------------------------------------------
# 6. CHART FUNCTION
# --------------------------------------------------

def show_chart(fig, height=400):
    fig.update_layout(
        height=height,
        template="plotly_white",
        margin=dict(l=25, r=25, t=65, b=35)
    )
    st.plotly_chart(fig, use_container_width=True)

# --------------------------------------------------
# 7. EXECUTIVE OVERVIEW
# --------------------------------------------------

st.header("1. Executive Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"${sales:,.2f}")
c2.metric("Gross Profit", f"${profit:,.2f}")
c3.metric("Total Orders", f"{orders:,}")
c4.metric("Units Sold", f"{units:,.0f}")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Unique Customers", f"{customers:,}")
c2.metric("Profit Margin", f"{margin:.2f}%")
c3.metric("Average Order Value", f"${average_order_value:,.2f}")
c4.metric("Total Cost", f"${cost:,.2f}")
display_explanation("Executive Overview")
# --------------------------------------------------
# 8. SALES TREND ANALYSIS
# --------------------------------------------------

st.header("2. Sales Trend Analysis")

monthly = filtered.groupby("YearMonth", as_index=False).agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
)

monthly["MonthDate"] = pd.to_datetime(monthly["YearMonth"] + "-01")

c1, c2 = st.columns(2)

with c1:
    show_chart(
        px.line(
            monthly, x="MonthDate", y="Sales",
            markers=True, title="Monthly Sales Trend"
        )
    )

with c2:
    show_chart(
        px.area(
            monthly, x="MonthDate", y="Sales",
            title="Monthly Sales Area Chart"
        )
    )

fig = go.Figure()

fig.add_bar(
    x=monthly["MonthDate"],
    y=monthly["Sales"],
    name="Sales"
)

fig.add_scatter(
    x=monthly["MonthDate"],
    y=monthly["Profit"],
    name="Gross Profit",
    mode="lines+markers",
    yaxis="y2"
)

fig.update_layout(
    title="Sales and Gross Profit Comparison",
    yaxis=dict(title="Sales"),
    yaxis2=dict(title="Gross Profit", overlaying="y", side="right")
)

show_chart(fig)

quarterly = filtered.groupby("Quarter", as_index=False).agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum")
)

show_chart(
    px.bar(
        quarterly,
        x="Quarter",
        y=["Sales", "Profit"],
        barmode="group",
        title="Quarterly Sales and Profit"
    )
)
display_explanation("Sales Trend Analysis")
# --------------------------------------------------
# 9. REGIONAL PERFORMANCE
# --------------------------------------------------

st.header("3. Regional Performance")

regional = filtered.groupby("Region", as_index=False).agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Orders=("Order ID", "nunique"),
    Units=("Units", "sum")
)

regional["Margin"] = np.where(
    regional["Sales"] != 0,
    regional["Profit"] / regional["Sales"] * 100,
    0
)

c1, c2 = st.columns(2)

with c1:
    show_chart(
        px.bar(
            regional.sort_values("Sales"),
            x="Sales", y="Region",
            orientation="h",
            title="Sales by Region"
        )
    )

with c2:
    show_chart(
        px.pie(
            regional,
            names="Region",
            values="Sales",
            hole=0.5,
            title="Regional Sales Contribution"
        )
    )

c1, c2 = st.columns(2)

with c1:
    show_chart(
        px.bar(
            regional,
            x="Region",
            y=["Sales", "Profit"],
            barmode="group",
            title="Regional Sales vs Profit"
        )
    )

with c2:
    show_chart(
        px.bar(
            regional,
            x="Region",
            y="Margin",
            title="Profit Margin by Region"
        )
    )

show_chart(
    px.treemap(
        regional,
        path=["Region"],
        values="Sales",
        color="Profit",
        title="Regional Revenue Treemap"
    )
)
display_explanation("Regional Performance")
# --------------------------------------------------
# 10. PRODUCT AND DIVISION ANALYSIS
# --------------------------------------------------

st.header("4. Product and Division Analysis")

product = filtered.groupby("Product Name", as_index=False).agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Units=("Units", "sum"),
    Cost=("Cost", "sum")
).sort_values("Sales", ascending=False)

c1, c2 = st.columns(2)

with c1:
    show_chart(
        px.bar(
            product.head(10).sort_values("Sales"),
            x="Sales",
            y="Product Name",
            orientation="h",
            title="Top 10 Products by Sales"
        ),
        450
    )

with c2:
    show_chart(
        px.bar(
            product.nlargest(10, "Profit").sort_values("Profit"),
            x="Profit",
            y="Product Name",
            orientation="h",
            title="Top 10 Products by Profit"
        ),
        450
    )

show_chart(
    px.treemap(
        product,
        path=["Product Name"],
        values="Sales",
        color="Profit",
        title="Product Revenue Treemap"
    ),
    460
)

show_chart(
    px.funnel(
        product.head(10),
        x="Sales",
        y="Product Name",
        title="Top Product Revenue Ranking"
    ),
    440
)

division = filtered.groupby("Division", as_index=False).agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Units=("Units", "sum")
)

c1, c2 = st.columns(2)

with c1:
    show_chart(
        px.pie(
            division,
            names="Division",
            values="Sales",
            hole=0.5,
            title="Division Sales Contribution"
        )
    )

with c2:
    show_chart(
        px.bar(
            division,
            x="Division",
            y=["Sales", "Profit"],
            barmode="group",
            title="Division Sales and Profit"
        )
    )

hierarchy = filtered.groupby(
    ["Region", "Division", "Product Name"],
    as_index=False
)["Sales"].sum()

show_chart(
    px.sunburst(
        hierarchy,
        path=["Region", "Division", "Product Name"],
        values="Sales",
        title="Region, Division and Product Analysis"
    ),
    540
)
display_explanation("Product and Division Analysis")
# --------------------------------------------------
# 11. CUSTOMER ANALYSIS
# --------------------------------------------------

st.header("5. Customer Analytics")

customer = filtered.groupby("Customer ID", as_index=False).agg(
    Sales=("Sales", "sum"),
    Profit=("Gross Profit", "sum"),
    Orders=("Order ID", "nunique")
)

c1, c2 = st.columns(2)

with c1:
    show_chart(
        px.bar(
            customer.nlargest(10, "Sales").sort_values("Sales"),
            x="Sales",
            y="Customer ID",
            orientation="h",
            title="Top 10 Customers by Revenue"
        )
    )

with c2:
    show_chart(
        px.scatter(
            customer,
            x="Orders",
            y="Sales",
            size="Profit",
            color="Sales",
            hover_name="Customer ID",
            title="Customer Orders vs Revenue"
        )
    )

show_chart(
    px.histogram(
        customer,
        x="Sales",
        nbins=25,
        title="Customer Revenue Distribution"
    )
)
display_explanation("Customer Analytics")
# --------------------------------------------------
# 12. FINANCIAL ANALYSIS
# --------------------------------------------------

st.header("6. Financial Performance")

c1, c2 = st.columns(2)

with c1:
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=margin,
            number={"suffix": "%"},
            title={"text": "Gross Profit Margin"},
            gauge={"axis": {"range": [0, 100]}}
        )
    )
    show_chart(fig, 350)

with c2:
    fig = go.Figure(
        go.Waterfall(
            measure=["relative", "relative", "total"],
            x=["Sales", "Cost", "Reported Gross Profit"],
            y=[sales, -cost, profit]
        )
    )
    fig.update_layout(title="Sales, Cost and Profit Waterfall")
    show_chart(fig, 350)

show_chart(
    px.scatter(
        filtered,
        x="Sales",
        y="Gross Profit",
        color="Division",
        hover_data=["Product Name", "Region"],
        title="Sales vs Gross Profit"
    )
)

show_chart(
    px.box(
        filtered,
        x="Division",
        y="Margin",
        color="Division",
        title="Profit Margin Distribution"
    )
)

show_chart(
    px.violin(
        filtered,
        x="Region",
        y="Sales",
        color="Region",
        box=True,
        title="Sales Distribution by Region"
    )
)
display_explanation("Financial Performance")
# --------------------------------------------------
# 13. STATISTICAL ANALYSIS
# --------------------------------------------------

st.header("7. Statistical Analysis")

c1, c2 = st.columns(2)

with c1:
    show_chart(
        px.histogram(
            filtered,
            x="Sales",
            nbins=35,
            title="Sales Distribution Histogram"
        )
    )

with c2:
    show_chart(
        px.box(
            filtered,
            x="Region",
            y="Sales",
            color="Region",
            title="Sales Spread by Region"
        )
    )

correlation = filtered[
    ["Sales", "Units", "Gross Profit", "Cost"]
].corr()

show_chart(
    px.imshow(
        correlation,
        text_auto=".2f",
        zmin=-1,
        zmax=1,
        title="Correlation Matrix"
    )
)
display_explanation("Financial Performance")
# --------------------------------------------------
# 14. SEASONALITY HEATMAP
# --------------------------------------------------

st.header("8. Sales Seasonality Analysis")

heatmap = filtered.pivot_table(
    index="Year",
    columns="Month",
    values="Sales",
    aggfunc="sum",
    fill_value=0
).reindex(columns=range(1, 13), fill_value=0)

show_chart(
    px.imshow(
        heatmap,
        aspect="auto",
        title="Monthly Sales Heatmap"
    ),
    360
)
display_explanation("Seasonality Analysis")
# --------------------------------------------------
# 15. PARETO ANALYSIS
# --------------------------------------------------

st.header("9. Pareto Analysis")

pareto = product.sort_values("Sales", ascending=False).copy()

pareto["Cumulative Share"] = (
    pareto["Sales"].cumsum() / pareto["Sales"].sum()
) * 100

fig = make_subplots(specs=[[{"secondary_y": True}]])

fig.add_bar(
    x=pareto["Product Name"],
    y=pareto["Sales"],
    name="Sales"
)

fig.add_scatter(
    x=pareto["Product Name"],
    y=pareto["Cumulative Share"],
    name="Cumulative Sales Share",
    mode="lines+markers",
    secondary_y=True
)

fig.update_layout(
    title="Product Revenue Pareto Chart",
    xaxis_tickangle=-45
)

show_chart(fig, 450)
display_explanation("Pareto Analysis")
# --------------------------------------------------
# 16. GEOGRAPHICAL ANALYSIS
# --------------------------------------------------

st.header("10. Geographical Sales Analysis")

if "State/Province" in filtered.columns:

    state = filtered.groupby(
        "State/Province", as_index=False
    )["Sales"].sum().nlargest(12, "Sales")

    show_chart(
        px.bar(
            state.sort_values("Sales"),
            x="Sales",
            y="State/Province",
            orientation="h",
            title="Top 12 States / Provinces"
        ),
        450
    )

if "City" in filtered.columns:

    city = filtered.groupby(
        "City", as_index=False
    )["Sales"].sum().nlargest(12, "Sales")

    show_chart(
        px.bar(
            city.sort_values("Sales"),
            x="Sales",
            y="City",
            orientation="h",
            title="Top 12 Cities by Sales"
        ),
        450
    )

# --------------------------------------------------
# 17. SHIPPING ANALYSIS
# --------------------------------------------------

st.header("11. Shipping and Order Fulfilment")

if "Ship Mode" in filtered.columns:

    shipping = filtered.groupby(
        "Ship Mode", as_index=False
    ).agg(
        Orders=("Order ID", "nunique"),
        Sales=("Sales", "sum")
    )

    c1, c2 = st.columns(2)

    with c1:
        show_chart(
            px.pie(
                shipping,
                names="Ship Mode",
                values="Orders",
                hole=0.5,
                title="Orders by Shipping Mode"
            )
        )

    with c2:
        show_chart(
            px.bar(
                shipping,
                x="Ship Mode",
                y="Sales",
                title="Sales by Shipping Mode"
            )
        )

if "Ship Date" in filtered.columns:

    shipping_days = filtered.dropna(
        subset=["Ship Date"]
    ).copy()

    shipping_days["Shipping Days"] = (
        shipping_days["Ship Date"]
        - shipping_days["Order Date"]
    ).dt.days

    shipping_days = shipping_days[
        shipping_days["Shipping Days"] >= 0
    ]

    if not shipping_days.empty:
        show_chart(
            px.box(
                shipping_days,
                x="Ship Mode",
                y="Shipping Days",
                color="Ship Mode",
                title="Order-to-Ship Time"
            )
        )

# --------------------------------------------------
# 18. AUTOMATED BUSINESS INSIGHTS
# --------------------------------------------------

st.header("12. Automated Business Summary")

best_region = regional.loc[
    regional["Sales"].idxmax(), "Region"
]

best_product = product.iloc[0]["Product Name"]

best_division = division.loc[
    division["Sales"].idxmax(), "Division"
]

best_customer = customer.loc[
    customer["Sales"].idxmax(), "Customer ID"
]

st.markdown(f"""
### Key Business Findings

- **Total Sales:** ${sales:,.2f}
- **Gross Profit:** ${profit:,.2f}
- **Profit Margin:** {margin:.2f}%
- **Leading Region:** {best_region}
- **Leading Product:** {best_product}
- **Leading Division:** {best_division}
- **Top Customer:** {best_customer}
- **Total Orders:** {orders:,}
- **Unique Customers:** {customers:,}

### Management Interpretation

Compare sales, profit and margin before prioritising a product or region.
Monthly trends can support sales planning, while product and customer
rankings can help identify important revenue contributors.
""")

# --------------------------------------------------
# 19. DATA TABLE AND DOWNLOAD
# --------------------------------------------------

st.header("13. Data Quality and Transaction Details")

a, b, c = st.columns(3)

a.metric("Total Dataset Rows", f"{len(df):,}")
b.metric("Filtered Rows", f"{len(filtered):,}")
c.metric(
    "Missing Values",
    f"{int(filtered.isna().sum().sum()):,}"
)

st.dataframe(filtered.head(100), use_container_width=True)

st.download_button(
    label="Download Filtered Dataset",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="Nassau_Candy_Filtered_Data.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "Nassau Candy Business Intelligence Dashboard | "
    "Python | Streamlit | Pandas | NumPy | Plotly"
)
display_explanation("Strategic Recommendations")
