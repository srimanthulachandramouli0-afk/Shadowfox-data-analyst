# ShadowFox Data Analyst Internship – Beginner Level

## Project
**Sales Data Analysis and Business Performance Dashboard**

## Objective
Analyze a small business sales dataset, clean and organize the data, calculate summary metrics, identify monthly/category/product/region trends, and present business-oriented insights in an interactive dashboard.

## Tools
- Python
- Pandas and NumPy – data handling and cleaning
- Streamlit – dashboard
- Plotly – charts
- Excel export – cleaned data and summary sheets

## Files
- `app.py` – complete dashboard and analysis code
- `requirements.txt` – required Python packages
- `sales_data.csv` – generated automatically the first time the app runs (or upload your own CSV)

## Run the project
1. Install Python 3.10 or newer.
2. Open a terminal in this project folder.
3. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the dashboard:
   ```bash
   streamlit run app.py
   ```
5. Open the local URL shown in the terminal.

## Dataset columns
`Order_ID`, `Order_Date`, `Product`, `Category`, `Region`, `Quantity`, `Unit_Price`, `Discount`, `Sales`, `Cost`

The app creates a reproducible sample dataset with 500 sales records if `sales_data.csv` does not exist. You can also upload a CSV with the same column names from the sidebar.

## Analysis included
- Data cleaning: duplicate removal, date conversion, numeric conversion, missing-value removal, and validation of positive quantities/non-negative amounts.
- KPIs: total sales, total profit, total orders, units sold, average order value, and profit margin.
- Monthly sales and profit trend.
- Category-wise sales and sales share.
- Top 10 products by sales.
- Regional sales comparison.
- Automatically generated business observations and recommendations.
- Download cleaned CSV and an Excel workbook with summary sheets.

## Important submission note
The dataset is synthetic and intended for learning. If ShadowFox requires an independently selected real dataset, replace the sample with a relevant dataset and verify all insights before submitting. Do not present sample findings as real company results.
