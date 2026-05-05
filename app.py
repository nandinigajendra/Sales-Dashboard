import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# Set page configuration
st.set_page_config(page_title="Retail Sales Dashboard", page_icon="📊", layout="wide")

# Dashboard Title
st.title("📊 Retail Sales Insights Dashboard")
st.markdown("An interactive dashboard to analyze retail sales performance, identifying trends and top-performing categories.")

# Generate mock data since this is a portfolio project
@st.cache_data
def load_data():
    np.random.seed(42)
    dates = pd.date_range(start="2023-01-01", end="2023-12-31")
    data = {
        "Date": np.random.choice(dates, size=1000),
        "Category": np.random.choice(["Electronics", "Clothing", "Home & Garden", "Sports", "Toys"], size=1000),
        "Region": np.random.choice(["North", "South", "East", "West"], size=1000),
        "Sales": np.random.uniform(10, 500, size=1000).round(2),
        "Profit": np.random.uniform(-10, 150, size=1000).round(2)
    }
    df = pd.DataFrame(data)
    df['Month'] = df['Date'].dt.to_period('M').astype(str)
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("Filters")
region_filter = st.sidebar.multiselect("Select Region", options=df["Region"].unique(), default=df["Region"].unique())
category_filter = st.sidebar.multiselect("Select Category", options=df["Category"].unique(), default=df["Category"].unique())

# Apply filters
filtered_df = df[(df["Region"].isin(region_filter)) & (df["Category"].isin(category_filter))]

# KPI Metrics
col1, col2, col3 = st.columns(3)
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_order = filtered_df["Sales"].mean()

col1.metric("Total Revenue", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")
col3.metric("Average Order Value", f"${avg_order:,.2f}")

st.divider()

# Charts
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Monthly Sales Trend")
    monthly_sales = filtered_df.groupby("Month")["Sales"].sum().reset_index()
    fig1 = px.line(monthly_sales, x="Month", y="Sales", markers=True, title="Revenue over Time")
    st.plotly_chart(fig1, use_container_width=True)

with col_chart2:
    st.subheader("Sales by Category")
    cat_sales = filtered_df.groupby("Category")["Sales"].sum().reset_index()
    fig2 = px.bar(cat_sales, x="Category", y="Sales", color="Category", title="Revenue Breakdown")
    st.plotly_chart(fig2, use_container_width=True)

st.divider()

# Detailed Data View
st.subheader("Raw Data View")
st.dataframe(filtered_df.sort_values("Date", ascending=False).head(100), use_container_width=True)
