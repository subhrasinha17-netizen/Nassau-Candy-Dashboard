
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from style import apply_custom_style
# ------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------

st.set_page_config(
    page_title="Nassau Candy Factory Optimization",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)
apply_custom_style()
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071426, #10243b, #071426);
    color: white;
}
h1, h2, h3 {
    color: white !important;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #142b45, #1b3b59);
    border: 1px solid #2c6684;
    padding: 14px;
    border-radius: 12px;
}
[data-testid="stMetricValue"] {
    color: #54d6e8 !important;
}
.stButton button {
    background: #087e8b;
    color: white;
    border-radius: 8px;
}
</style>
""", unsafe_allow_html=True)

st.title("🏭 Factory Reallocation & Shipping Optimization Recommendation System")
st.subheader("Nassau Candy Distributor")
st.caption("Interactive Business Intelligence and Decision Support Dashboard")

# ------------------------------------------------
# DATA PREPARATION
# ------------------------------------------------

REQUIRED_COLUMNS = [
    "Order ID", "Order Date", "Ship Date", "Ship Mode",
    "Customer ID", "Region", "Division", "Product Name",
    "Sales", "Units", "Gross Profit", "Cost"
]

def prepare_data(data):

    data = data.copy()
    data.columns = data.columns.astype(str).str.strip()

    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in data.columns
    ]

    if missing:
        raise ValueError(
            "Missing columns: " + ", ".join(missing)
        )

    for col in ["Sales", "Units", "Gross Profit", "Cost"]:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    data["Order Date"] = pd.to_datetime(
        data["Order Date"], errors="coerce", dayfirst=True
    )

    data["Ship Date"] = pd.to_datetime(
        data["Ship Date"], errors="coerce", dayfirst=True
    )

    data["Lead Time (Days)"] = (
        data["Ship Date"] - data["Order Date"]
    ).dt.days

    data["Profit Margin (%)"] = np.where(
        data["Sales"] > 0,
        data["Gross Profit"] / data["Sales"] * 100,
        np.nan
    )

    data["Order Month"] = (
        data["Order Date"].dt.to_period("M").astype(str)
    )

    return data


# ------------------------------------------------
# DATA UPLOAD
# ------------------------------------------------

with st.sidebar:

    st.header("📂 Dataset Upload")

    uploaded_file = st.file_uploader(
        "Upload Nassau Candy Distributor CSV",
        type=["csv"]
    )

if uploaded_file is not None:

    raw_data = pd.read_csv(uploaded_file)

else:

    try:
        raw_data = pd.read_csv(
            "Nassau Candy Distributor.csv"
        )

    except FileNotFoundError:

        st.warning(
            "Please upload Nassau Candy Distributor.csv "
            "using the sidebar."
        )

        st.stop()


try:

    df = prepare_data(raw_data)

except Exception as error:

    st.error(f"Dataset Error: {error}")
    st.stop()


# ------------------------------------------------
# SIDEBAR FILTERS
# ------------------------------------------------

def get_options(column):

    values = sorted(
        df[column].dropna().astype(str).unique()
    )

    return ["All"] + values


with st.sidebar:

    st.header("🔎 Dashboard Filters")

    region_filter = st.selectbox(
        "Select Region",
        get_options("Region")
    )

    division_filter = st.selectbox(
        "Select Division",
        get_options("Division")
    )

    product_filter = st.selectbox(
        "Select Product",
        get_options("Product Name")
    )

    ship_filter = st.selectbox(
        "Select Ship Mode",
        get_options("Ship Mode")
    )

    st.divider()

    st.subheader("⚖️ Optimization Priority")

    speed_priority = st.slider(
        "Shipping Speed Priority",
        0, 100, 50, 5
    )

    st.caption(
        f"Speed: {speed_priority}% | "
        f"Profitability: {100-speed_priority}%"
    )


filtered = df.copy()

filters = [
    ("Region", region_filter),
    ("Division", division_filter),
    ("Product Name", product_filter),
    ("Ship Mode", ship_filter)
]

for column, selection in filters:

    if selection != "All":

        filtered = filtered[
            filtered[column].astype(str) == selection
        ]


# ------------------------------------------------
# DASHBOARD TABS
# ------------------------------------------------

overview, factory, whatif, recommendation, risk, data_tab = st.tabs([
    "📊 Executive Overview",
    "🏭 Factory Simulator",
    "🔄 What-If Analysis",
    "💡 Recommendations",
    "⚠️ Risk & Impact",
    "🧾 Data & Model"
])


# =================================================
# 1. EXECUTIVE OVERVIEW
# =================================================

with overview:

    st.header("Executive Overview")

    col1, col2, col3, col4 = st.columns(4)

    total_sales = filtered["Sales"].sum()
    total_profit = filtered["Gross Profit"].sum()

    col1.metric(
        "Total Sales",
        f"${total_sales:,.2f}"
    )

    col2.metric(
        "Gross Profit",
        f"${total_profit:,.2f}"
    )

    col3.metric(
        "Total Orders",
        f"{filtered['Order ID'].nunique():,}"
    )

    col4.metric(
        "Units Sold",
        f"{filtered['Units'].sum():,.0f}"
    )

    col5, col6, col7, col8 = st.columns(4)

    col5.metric(
        "Customers",
        f"{filtered['Customer ID'].nunique():,}"
    )

    margin = (
        total_profit / total_sales * 100
        if total_sales else 0
    )

    col6.metric(
        "Profit Margin",
        f"{margin:.2f}%"
    )

    average_order = (
        filtered.groupby("Order ID")["Sales"].sum().mean()
        if not filtered.empty else 0
    )

    col7.metric(
        "Average Order Value",
        f"${average_order:,.2f}"
    )

    col8.metric(
        "Total Records",
        f"{len(filtered):,}"
    )

    st.divider()

    left, right = st.columns(2)

    monthly_sales = (
        filtered.dropna(subset=["Order Date"])
        .groupby("Order Month", as_index=False)
        .agg(Sales=("Sales", "sum"))
    )

    with left:

        st.subheader("Monthly Sales Trend")

        if not monthly_sales.empty:

            fig = px.line(
                monthly_sales,
                x="Order Month",
                y="Sales",
                markers=True,
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with right:

        st.subheader("Regional Sales Performance")

        regional = (
            filtered.groupby("Region", as_index=False)
            .agg(Sales=("Sales", "sum"))
        )

        if not regional.empty:

            fig = px.bar(
                regional,
                x="Region",
                y="Sales",
                color="Sales",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    left, right = st.columns(2)

    with left:

        st.subheader("Division-wise Sales")

        division = (
            filtered.groupby("Division", as_index=False)
            .agg(Sales=("Sales", "sum"))
        )

        if not division.empty:

            fig = px.pie(
                division,
                names="Division",
                values="Sales",
                hole=0.45,
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    with right:

        st.subheader("Top 10 Products")

        top_products = (
            filtered.groupby("Product Name", as_index=False)
            .agg(Sales=("Sales", "sum"))
            .nlargest(10, "Sales")
        )

        if not top_products.empty:

            fig = px.bar(
                top_products,
                x="Sales",
                y="Product Name",
                orientation="h",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


# =================================================
# 2. FACTORY OPTIMIZATION SIMULATOR
# =================================================

with factory:

    st.header("🏭 Factory Optimization Simulator")

    st.write(
        "Select a product to analyse its sales, "
        "profitability and regional demand."
    )

    products = sorted(
        filtered["Product Name"].dropna().unique()
    )

    if products:

        selected_product = st.selectbox(
            "Select Product",
            products,
            key="factory_product"
        )

        product_data = filtered[
            filtered["Product Name"] == selected_product
        ]

        a, b, c = st.columns(3)

        a.metric(
            "Product Sales",
            f"${product_data['Sales'].sum():,.2f}"
        )

        b.metric(
            "Gross Profit",
            f"${product_data['Gross Profit'].sum():,.2f}"
        )

        c.metric(
            "Units Sold",
            f"{product_data['Units'].sum():,.0f}"
        )

        st.subheader("Product Demand Across Regions")

        demand = (
            product_data.groupby("Region", as_index=False)
            .agg(Units=("Units", "sum"))
        )

        if not demand.empty:

            fig = px.bar(
                demand,
                x="Region",
                y="Units",
                color="Units",
                template="plotly_dark"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

    st.warning(
        "Factory IDs, factory locations, capacities and "
        "product-to-factory eligibility are not available "
        "in the supplied dataset. Genuine factory-level "
        "predictions require these additional inputs."
    )


# =================================================
# 3. WHAT-IF SCENARIO ANALYSIS
# =================================================

with whatif:

    st.header("🔄 What-If Scenario Analysis")

    st.write(
        "Upload supplementary factory-level scenario data "
        "to compare current and alternative factory assignments."
    )

    st.markdown("""
    Required columns in the supplementary CSV:

    - Factory
    - Product Name
    - Region
    - Predicted Lead Time (Days)
    - Shipping Cost
    - Capacity Units
    """)

    factory_file = st.file_uploader(
        "Upload Factory Scenario CSV",
        type=["csv"],
        key="factory_csv"
    )

    if factory_file is not None:

        scenario = pd.read_csv(factory_file)

        required = [
            "Factory",
            "Product Name",
            "Region",
            "Predicted Lead Time (Days)",
            "Shipping Cost",
            "Capacity Units"
        ]

        missing = [
            col for col in required
            if col not in scenario.columns
        ]

        if missing:

            st.error(
                "Missing columns: " + ", ".join(missing)
            )

        else:

            for col in [
                "Predicted Lead Time (Days)",
                "Shipping Cost",
                "Capacity Units"
            ]:

                scenario[col] = pd.to_numeric(
                    scenario[col],
                    errors="coerce"
                )

            p = st.selectbox(
                "Select Product",
                sorted(scenario["Product Name"].dropna().unique()),
                key="scenario_product"
            )

            r = st.selectbox(
                "Select Region",
                sorted(scenario["Region"].dropna().unique()),
                key="scenario_region"
            )

            comparison = scenario[
                (scenario["Product Name"] == p) &
                (scenario["Region"] == r)
            ].dropna(
                subset=[
                    "Predicted Lead Time (Days)",
                    "Shipping Cost"
                ]
            ).copy()

            if not comparison.empty:

                lead = comparison["Predicted Lead Time (Days)"]
                cost = comparison["Shipping Cost"]

                lead_range = lead.max() - lead.min()
                cost_range = cost.max() - cost.min()

                speed_score = (
                    1 - (lead - lead.min()) / lead_range
                    if lead_range else pd.Series(1.0, index=lead.index)
                )

                profit_score = (
                    1 - (cost - cost.min()) / cost_range
                    if cost_range else pd.Series(1.0, index=cost.index)
                )

                speed_weight = speed_priority / 100

                comparison["Scenario Score"] = (
                    speed_weight * speed_score +
                    (1 - speed_weight) * profit_score
                )

                comparison = comparison.sort_values(
                    "Scenario Score",
                    ascending=False
                )

                best = comparison.iloc[0]

                st.success(
                    f"Best scenario under supplied assumptions: "
                    f"{best['Factory']}"
                )

                a, b, c = st.columns(3)

                a.metric(
                    "Predicted Lead Time",
                    f"{best['Predicted Lead Time (Days)']:.1f} days"
                )

                b.metric(
                    "Shipping Cost",
                    f"${best['Shipping Cost']:,.2f}"
                )

                c.metric(
                    "Capacity",
                    f"{best['Capacity Units']:,.0f}"
                )

                fig = px.bar(
                    comparison,
                    x="Factory",
                    y="Predicted Lead Time (Days)",
                    color="Scenario Score",
                    template="plotly_dark"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                st.dataframe(
                    comparison,
                    use_container_width=True
                )

            else:

                st.warning(
                    "No matching scenario data found."
                )

    else:

        st.info(
            "Upload factory-level scenario data to activate "
            "the factory comparison."
        )


# =================================================
# 4. RECOMMENDATION DASHBOARD
# =================================================

with recommendation:

    st.header("💡 Recommendation Dashboard")

    st.write(
        "Business review priorities based on historical "
        "regional sales and profitability."
    )

    regional = (
        filtered.groupby("Region", as_index=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Gross Profit", "sum"),
            Units=("Units", "sum")
        )
    )

    if not regional.empty:

        regional["Profit Margin (%)"] = np.where(
            regional["Sales"] > 0,
            regional["Profit"] / regional["Sales"] * 100,
            np.nan
        )

        st.subheader("Regional Performance Ranking")

        st.dataframe(
            regional.sort_values(
                "Sales",
                ascending=False
            ),
            use_container_width=True
        )

        highest_sales = regional.sort_values(
            "Sales",
            ascending=False
        ).iloc[0]

        lowest_margin = regional.sort_values(
            "Profit Margin (%)"
        ).iloc[0]

        st.markdown(
            f"- Review distribution readiness in "
            f"**{highest_sales['Region']}**, the highest-sales "
            f"region under the current filters."
        )

        st.markdown(
            f"- Investigate product mix and costs in "
            f"**{lowest_margin['Region']}**, which has the "
            f"lowest observed gross margin under the current filters."
        )

        st.markdown(
            "- Validate factory locations, capacities and product "
            "eligibility before proposing reassignment."
        )

        st.markdown(
            "- Compare alternative assignments using shipping "
            "lead time, cost, capacity and profit impact."
        )


# =================================================
# 5. RISK AND IMPACT PANEL
# =================================================

with risk:

    st.header("⚠️ Risk & Impact Panel")

    total_sales = filtered["Sales"].sum()
    total_profit = filtered["Gross Profit"].sum()

    margin = (
        total_profit / total_sales * 100
        if total_sales else 0
    )

    a, b, c = st.columns(3)

    a.metric(
        "Gross Profit",
        f"${total_profit:,.2f}"
    )

    b.metric(
        "Gross Margin",
        f"{margin:.2f}%"
    )

    lead_time = (
        filtered["Ship Date"] -
        filtered["Order Date"]
    ).dt.days

    invalid_count = int(
        (
            lead_time.notna() &
            ~lead_time.between(0, 90)
        ).sum()
    )

    c.metric(
        "Suspicious Lead-Time Records",
        f"{invalid_count:,}"
    )

    st.subheader("Important Operational Risks")

    st.markdown("""
    - **Factory Data Gap:** Factory IDs, locations and capacity
      information are not included in the supplied dataset.

    - **Shipping Date Validation:** Order dates and ship dates
      should be checked before calculating reliable lead times.

    - **Profitability Risk:** Any proposed reassignment should
      consider gross profit and additional shipping costs.

    - **Operational Risk:** Factory capacity and product
      eligibility must be checked before implementation.
    """)

    if invalid_count > 0:

        st.warning(
            f"{invalid_count:,} records have lead times outside "
            "the 0–90 day validation range. Review these dates."
        )

    st.subheader("Sales vs Gross Profit")

    if not filtered.empty:

        fig = px.scatter(
            filtered,
            x="Sales",
            y="Gross Profit",
            color="Region",
            hover_data=["Product Name", "Ship Mode"],
            template="plotly_dark"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# =================================================
# 6. DATA AND MODEL
# =================================================

with data_tab:

    st.header("🧾 Data & Model")

    st.write(
        f"Dataset contains {len(df):,} rows "
        f"and {len(df.columns)} columns."
    )

    st.subheader("Dataset Columns")

    st.write(", ".join(df.columns))

    st.subheader("Lead-Time Validation")

    lead_time = (
        df["Ship Date"] - df["Order Date"]
    ).dt.days

    valid = lead_time.between(0, 90)

    st.metric(
        "Lead Times Between 0 and 90 Days",
        f"{int(valid.sum()):,}"
    )

    st.metric(
        "Lead Times Outside Validation Range",
        f"{int((lead_time.notna() & ~valid).sum()):,}"
    )

    st.info(
        "A reliable predictive model should only be trained "
        "after validating the date values and obtaining the "
        "factory-level predictors required by the project."
    )

    st.subheader("Dataset Preview")

    st.dataframe(
        filtered.head(200),
        use_container_width=True
    )

    st.download_button(
        "⬇️ Download Filtered Dataset",
        filtered.to_csv(index=False).encode("utf-8"),
        file_name="Nassau_Candy_Filtered_Data.csv",
        mime="text/csv"
    )


# ------------------------------------------------
# FOOTER
# ------------------------------------------------

st.divider()

st.caption(
    "Developed using Python, Pandas, NumPy, Plotly and Streamlit."
)
