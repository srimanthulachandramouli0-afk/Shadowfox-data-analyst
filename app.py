import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="ShadowFox Sales Dashboard", page_icon="📊", layout="wide")

DATA_FILE = Path("sales_data.csv")

def create_sample_data():
    rng = np.random.default_rng(42)
    dates = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    products = {
        "Electronics": ["Headphones", "Keyboard", "Mouse", "Monitor"],
        "Furniture": ["Office Chair", "Desk", "Bookshelf", "Lamp"],
        "Stationery": ["Notebook", "Pen Set", "Stapler", "Marker Pack"],
        "Accessories": ["Water Bottle", "Backpack", "Phone Case", "Travel Mug"],
    }
    regions = ["North", "South", "East", "West"]
    rows = []
    for i in range(500):
        category = rng.choice(list(products))
        product = rng.choice(products[category])
        date = pd.Timestamp(rng.choice(dates))
        quantity = int(rng.integers(1, 11))
        unit_price = round(float(rng.uniform(100, 5000)), 2)
        discount = float(rng.choice([0, 0.05, 0.10, 0.15]))
        revenue = round(quantity * unit_price * (1 - discount), 2)
        cost = round(revenue * float(rng.uniform(0.55, 0.85)), 2)
        rows.append({
            "Order_ID": f"ORD{i+1:04d}",
            "Order_Date": date.strftime("%Y-%m-%d"),
            "Product": product,
            "Category": category,
            "Region": rng.choice(regions),
            "Quantity": quantity,
            "Unit_Price": unit_price,
            "Discount": discount,
            "Sales": revenue,
            "Cost": cost,
        })
    return pd.DataFrame(rows)

def clean_data(df):
    df = df.copy()
    df.columns = df.columns.str.strip()
    required = ["Order_ID", "Order_Date", "Product", "Category", "Region",
                "Quantity", "Unit_Price", "Discount", "Sales", "Cost"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    df = df.drop_duplicates()
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
    numeric = ["Quantity", "Unit_Price", "Discount", "Sales", "Cost"]
    for col in numeric:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = df.dropna(subset=["Order_Date", "Product", "Category", "Region"] + numeric)
    df = df[(df["Quantity"] > 0) & (df["Unit_Price"] >= 0) & (df["Sales"] >= 0) & (df["Cost"] >= 0)]
    df["Profit"] = (df["Sales"] - df["Cost"]).round(2)
    df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    return df

st.title("📊 Sales Data Analysis & Business Performance Dashboard")
st.caption("ShadowFox Data Analyst Internship | Beginner Level")

with st.sidebar:
    st.header("Dataset")
    uploaded = st.file_uploader("Upload your sales CSV (optional)", type=["csv"])
    st.info("If you do not upload a file, the project uses a generated sample sales dataset.")

try:
    if uploaded is not None:
        raw = pd.read_csv(uploaded)
    elif DATA_FILE.exists():
        raw = pd.read_csv(DATA_FILE)
    else:
        raw = create_sample_data()
        raw.to_csv(DATA_FILE, index=False)
    df = clean_data(raw)
except Exception as e:
    st.error(f"Could not process the dataset: {e}")
    st.stop()

if df.empty:
    st.warning("No valid rows found. Please upload a CSV with valid sales records.")
    st.stop()

st.subheader("1. Dataset Overview")
c1, c2, c3 = st.columns(3)
c1.metric("Total records", f"{len(df):,}")
c2.metric("Unique products", f"{df['Product'].nunique():,}")
c3.metric("Categories", f"{df['Category'].nunique():,}")
st.dataframe(df.head(10), use_container_width=True)

st.subheader("2. Key Summary Metrics")
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
avg_order_value = total_sales / total_orders if total_orders else 0
profit_margin = (total_profit / total_sales * 100) if total_sales else 0

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Total Sales", f"₹{total_sales:,.0f}")
k2.metric("Total Profit", f"₹{total_profit:,.0f}")
k3.metric("Total Orders", f"{total_orders:,}")
k4.metric("Units Sold", f"{total_quantity:,}")
k5.metric("Profit Margin", f"{profit_margin:.1f}%")
st.write(f"**Average Order Value:** ₹{avg_order_value:,.2f}")

st.subheader("3. Sales Trend Analysis")
monthly = df.groupby("Month", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
fig_month = px.line(monthly, x="Month", y=["Sales", "Profit"], markers=True,
                    title="Monthly Sales and Profit Trend")
st.plotly_chart(fig_month, use_container_width=True)

left, right = st.columns(2)
category = df.groupby("Category", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
with left:
    st.plotly_chart(px.bar(category, x="Category", y="Sales", title="Sales by Category",
                           text_auto=".2s"), use_container_width=True)
with right:
    st.plotly_chart(px.pie(category, names="Category", values="Sales",
                           title="Category-wise Sales Share"), use_container_width=True)

st.subheader("4. Product and Regional Performance")
p1, p2 = st.columns(2)
top_products = df.groupby("Product", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False).head(10)
with p1:
    st.plotly_chart(px.bar(top_products.sort_values("Sales"), x="Sales", y="Product",
                           orientation="h", title="Top 10 Products by Sales"),
                    use_container_width=True)
region = df.groupby("Region", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum"))
with p2:
    st.plotly_chart(px.bar(region, x="Region", y="Sales", title="Regional Sales Comparison",
                           text_auto=".2s"), use_container_width=True)

st.subheader("5. Business Insights and Conclusions")
best_category = category.loc[category["Sales"].idxmax(), "Category"]
best_product = top_products.iloc[0]["Product"]
best_region = region.loc[region["Sales"].idxmax(), "Region"]
best_month = monthly.loc[monthly["Sales"].idxmax(), "Month"]
low_category = category.loc[category["Sales"].idxmin(), "Category"]
st.markdown(f"""
- **Top-performing category:** {best_category} generated the highest sales.
- **Top-performing product:** {best_product} recorded the highest product-level sales.
- **Best-performing region:** {best_region} contributed the highest regional sales.
- **Best sales month:** {best_month} had the highest monthly sales.
- **Lowest-performing category:** {low_category} had the lowest sales among the categories.
- Overall profit was **₹{total_profit:,.2f}**, with a profit margin of **{profit_margin:.1f}%**.
""")
st.write("**Business recommendation:** Review the reasons behind low-performing categories and regions, maintain stock for top-selling products, and compare monthly performance to plan promotions and inventory.")

st.subheader("6. Download Outputs")
csv = df.to_csv(index=False).encode("utf-8")
st.download_button("Download cleaned dataset (CSV)", csv, "cleaned_sales_data.csv", "text/csv")
excel_buffer = None
try:
    import io
    excel_buffer = io.BytesIO()
    with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
        monthly.to_excel(writer, sheet_name="Monthly_Summary", index=False)
        category.to_excel(writer, sheet_name="Category_Summary", index=False)
        region.to_excel(writer, sheet_name="Region_Summary", index=False)
    st.download_button("Download analysis workbook (Excel)", excel_buffer.getvalue(),
                       "sales_analysis.xlsx",
                       "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
except Exception:
    st.info("Excel export needs openpyxl. Install it using: pip install openpyxl")

st.caption("Note: This is a sample practice dataset. Replace it with your own relevant business dataset before final submission if required.")
