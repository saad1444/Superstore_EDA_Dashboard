import streamlit as st
import pandas as pd
import plotly.express as px

# App Title
st.set_page_config(page_title="Superstore EDA Dashboard", layout="wide")
st.title("📊 Superstore Sales Dashboard")
st.markdown("Analyze sales and profit performance across regions, categories, and more.")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("SampleSuperstore.csv")
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Ship Date'] = pd.to_datetime(df['Ship Date'])
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filter Data")
region = st.sidebar.multiselect("Select Region:", df["Region"].unique(), default=df["Region"].unique())
category = st.sidebar.multiselect("Select Category:", df["Category"].unique(), default=df["Category"].unique())

filtered_df = df[(df["Region"].isin(region)) & (df["Category"].isin(category))]

# KPIs
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_discount = filtered_df["Discount"].mean()

col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Sales", f"${total_sales:,.0f}")
col2.metric("📈 Total Profit", f"${total_profit:,.0f}")
col3.metric("🏷️ Avg Discount", f"{avg_discount*100:.1f}%")

st.divider()

# Charts
tab1, tab2, tab3 = st.tabs(["Sales by Category", "Profit by Region", "Discount vs Profit"])

with tab1:
    fig1 = px.bar(filtered_df.groupby("Sub-Category")["Sales"].sum().reset_index(),
                  x="Sub-Category", y="Sales", color="Sales", title="Sales by Sub-Category",
                  color_continuous_scale="Blues")
    st.plotly_chart(fig1, use_container_width=True)

with tab2:
    fig2 = px.bar(filtered_df.groupby("Region")["Profit"].sum().reset_index(),
                  x="Region", y="Profit", color="Profit", title="Profit by Region",
                  color_continuous_scale="Viridis")
    st.plotly_chart(fig2, use_container_width=True)

with tab3:
    fig3 = px.scatter(filtered_df, x="Discount", y="Profit", color="Category",
                      title="Discount vs Profit", size="Sales")
    st.plotly_chart(fig3, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("📊 **Built by Muhammad Saad | Superstore Data Science Project**")
