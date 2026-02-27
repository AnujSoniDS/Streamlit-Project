import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- Page Config ----------------
st.set_page_config(page_title="Blinkit Sales Dashboard", layout="wide")

# ---------------- Yellow Sidebar ----------------
st.markdown("""
<style>
section[data-testid="stSidebar"] {
    background-color: #FFD700;
}
</style>
""", unsafe_allow_html=True)

# ---------------- Load Data ----------------
df = pd.read_excel("BlinkIT Grocery Data.xlsx")

# ---------------- Sidebar ----------------
st.sidebar.image("blinkit_logo.png", width=160)
st.sidebar.title("Blinkit")
st.sidebar.caption("India’s Last Minute App")

location = st.sidebar.multiselect(
    "Outlet Location",
    options=df["Outlet Location Type"].unique(),
    default=df["Outlet Location Type"].unique()
)

size = st.sidebar.multiselect(
    "Outlet Size",
    options=df["Outlet Size"].unique(),
    default=df["Outlet Size"].unique()
)

outlet_type = st.sidebar.multiselect(
    "Outlet Type",
    options=df["Outlet Type"].unique(),
    default=df["Outlet Type"].unique()
)

# ---------------- Apply Filters ----------------
filtered_df = df[
    (df["Outlet Location Type"].isin(location)) &
    (df["Outlet Size"].isin(size)) &
    (df["Outlet Type"].isin(outlet_type))
]

# ---------------- KPI Calculations ----------------
total_sales = filtered_df["Sales"].sum()
avg_sales = filtered_df["Sales"].mean()
total_items = filtered_df.shape[0]
avg_rating = filtered_df["Rating"].mean()

# ---------------- Title ----------------
st.title("Blinkit Sales Dashboard")

# ---------------- KPI Row ----------------
c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"${total_sales:,.0f}")
c2.metric("Average Sales", f"${avg_sales:,.2f}")
c3.metric("Total Items", total_items)
c4.metric("Average Rating", f"{avg_rating:.1f}")

st.divider()

# ---------------- Charts Section 1 ----------------
col1, col2 = st.columns(2)

with col1:
    st.subheader("Outlet Establishment Trend")
    trend_data = filtered_df.groupby("Outlet Establishment Year")["Sales"].sum()
    fig, ax = plt.subplots(figsize=(8,4))
    ax.plot(trend_data.index, trend_data.values, marker="o", linewidth=2)
    ax.set_xlabel("Year")
    ax.set_ylabel("Total Sales")
    ax.grid(True)
    st.pyplot(fig, use_container_width=True)

with col2:
    st.subheader("Fat Content Distribution")
    fat_data = filtered_df.groupby("Item Fat Content")["Sales"].sum()
    fig2, ax2 = plt.subplots(figsize=(6,4))
    ax2.pie(fat_data.values, labels=fat_data.index, autopct="%1.1f%%")
    ax2.axis("equal")
    st.pyplot(fig2, use_container_width=True)

st.divider()

# ---------------- Charts Section 2 ----------------
col3, col4 = st.columns(2)

with col3:
    st.subheader("Sales by Outlet Location")
    location_data = filtered_df.groupby("Outlet Location Type")["Sales"].sum()
    st.bar_chart(location_data, use_container_width=True)

with col4:
    st.subheader("Top 5 Item Types by Sales")
    top_items = (
        filtered_df.groupby("Item Type")["Sales"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )
    st.bar_chart(top_items, use_container_width=True)

st.divider()

# ---------------- Data Table ----------------
st.subheader("Filtered Data")
st.dataframe(filtered_df, use_container_width=True)