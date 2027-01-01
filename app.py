
import streamlit as st
import pandas as pd
import plotly.express as px

# Page settings
st.set_page_config(
    page_title="Nassau Candy Dashboard",
    page_icon="🍬",
    layout="wide"
)

# Title
st.title("🍬 Nassau Candy Distributor")
st.subheader("Sales Performance Analytics Dashboard")

# Load dataset
df = pd.read_csv("Nassau Candy Distributor.csv")

df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    dayfirst=True,
    errors="coerce"
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    df["Region"].dropna().unique(),
    default=df["Region"].dropna().unique().tolist()
)

divisions = st.sidebar.multiselect(
    "Select Division",
    df["Division"].dropna().unique(),
    default=df["Division"].dropna().unique().tolist()
)

# Filter data
data = df[
    (df["Region"].isin(regions)) &
    (df["Division"].isin(divisions))
].copy()

# Date filter
valid_dates = data["Order Date"].dropna()

if not valid_dates.empty:
    start = st.sidebar.date_input(
        "Start Date",
        valid_dates.min().date()
    )

    end = st.sidebar.date_input(
        "End Date",
        valid_dates.max().date()
    )

    data = data[
        data["Order Date"].dt.date.between(start, end)
    ]

# KPI section
st.header("Sales Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"${data['Sales'].sum():,.2f}")
c2.metric("Gross Profit", f"${data['Gross Profit'].sum():,.2f}")
c3.metric("Units Sold", f"{data['Units'].sum():,}")
c4.metric("Total Orders", f"{data['Order ID'].nunique():,}")

st.divider()

# Regional sales
st.header("Regional Sales Analysis")

region_sales = data.groupby(
    "Region", as_index=False
)["Sales"].sum()

fig1 = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    color="Region",
    title="Sales by Region"
)

st.plotly_chart(fig1, use_container_width=True)

# Product analysis
st.header("Product Performance")

product_sales = data.groupby(
    "Product Name", as_index=False
)["Sales"].sum().sort_values(
    "Sales", ascending=False
)

fig2 = px.bar(
    product_sales,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Product-wise Sales"
)

st.plotly_chart(fig2, use_container_width=True)

# Monthly sales
st.header("Monthly Sales Trend")

monthly = data.dropna(subset=["Order Date"]).copy()

monthly["Month"] = monthly["Order Date"].dt.to_period("M").astype(str)

monthly_sales = monthly.groupby(
    "Month", as_index=False
)["Sales"].sum()

fig3 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Performance"
)

st.plotly_chart(fig3, use_container_width=True)

# Division analysis
st.header("Division-wise Sales")

division_sales = data.groupby(
    "Division", as_index=False
)["Sales"].sum()

fig4 = px.pie(
    division_sales,
    names="Division",
    values="Sales",
    hole=0.4
)

st.plotly_chart(fig4, use_container_width=True)
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.plotly_chart(fig2, use_container_width=True)
# Data preview
st.header("Sales Data Records")
st.dataframe(data, use_container_width=True)

# Download option
st.download_button(
    "Download Filtered Data",
    data=data.to_csv(index=False).encode("utf-8"),
    file_name="Nassau_Candy_Filtered_Data.csv",
    mime="text/csv"
)
