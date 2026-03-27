import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# 1. Load Data
# Use the encoding we discussed earlier
df = pd.read_csv('Global Superstore Dataset.csv', encoding='ISO-8859-1')

# 2. Clean Data
df['Order Date'] = pd.to_datetime(df['Order Date'], dayfirst=True)
df = df.dropna()

# 3. Streamlit UI
st.title("Global Superstore Business Dashboard")
st.write("Analyze sales, profit, and customer performance")

# Show the data (optional)
st.dataframe(df.head())


# Sidebar Filters

st.sidebar.header("Filter Options")

region = st.sidebar.multiselect(
    "Select Region",
    df['Region'].unique(),
    default=df['Region'].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    df['Category'].unique(),
    default=df['Category'].unique()
)

sub_category = st.sidebar.multiselect(
    "Select Sub-Category",
    df['Sub-Category'].unique(),
    default=df['Sub-Category'].unique()
)


# Apply filters

filtered_df = df[
    (df['Region'].isin(region)) &
    (df['Category'].isin(category)) &
    (df['Sub-Category'].isin(sub_category))
]


# Calculate KPIs
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()

# Display KPIs
st.subheader("Key Performance Indicators")

col1, col2 = st.columns(2)

col1.metric("Total Sales", f"${total_sales:,.2f}")
col2.metric("Total Profit", f"${total_profit:,.2f}")


## Sales By Category (Bar Chart)

st.subheader("Sales by Category")

sales_category = filtered_df.groupby('Category')['Sales'].sum()

fig, ax = plt.subplots()
sales_category.plot(kind='bar', ax=ax)

st.pyplot(fig)


# Profit by Region

st.subheader("Profit by Region")

profit_region = filtered_df.groupby('Region')['Profit'].sum()

fig, ax = plt.subplots()
profit_region.plot(kind='bar', ax=ax)

st.pyplot(fig)

# Top 5 Customers

st.subheader("Top 5 Customers by Sales")

top_customers = (
    filtered_df.groupby('Customer Name')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

st.write(top_customers)

# Data Table View

st.subheader("Filtered Data")
st.dataframe(filtered_df)

