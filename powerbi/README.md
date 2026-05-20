# Power BI Dashboard Guide

This directory contains the files and data extracts necessary to build the 5 highly-requested Power BI dashboards for your portfolio.

## Prerequisites
1. Run `python analytics_export.py` in the `../python/` folder to generate the latest CSVs into the `export/` folder.
2. Open `dashboard.pbix` in Power BI Desktop.
3. Import the generated CSVs as your data sources.

## Dashboard Architectures

### DASHBOARD 1 — Executive Overview
**Data Source:** `executive_overview.csv`
*   **KPI Cards:** Total Revenue, Total Orders, Average Cancellation Rate.
*   **Line Chart:** Revenue & Orders Trend over time (Date hierarchy).
*   **Gauge Chart:** Cancellation rate vs Target (e.g., < 5%).

### DASHBOARD 2 — Customer Analytics
**Data Source:** `customer_cohorts.csv`
*   **Donut Chart:** Customer Segmentation by Loyalty Tier (Gold, Silver, etc.).
*   **Scatter Plot:** Lifetime Orders (X-axis) vs Lifetime Value (Y-axis) to identify high-value clusters.
*   **Table:** Top 100 Customers by Lifetime Value.

### DASHBOARD 3 — Restaurant Intelligence
**Data Source:** `restaurant_performance.csv`
*   **Bar Chart:** Top 10 Cuisines by Total Revenue.
*   **Scatter Plot:** Average Rating vs Total Orders (identifying popular but low-rated, or highly-rated but unknown restaurants).
*   **Map Visual:** Revenue by City Name.

### DASHBOARD 4 — Delivery Operations
**Data Source:** `delivery_delays.csv`
*   **Heatmap (Matrix):** Average Delay Minutes by City and Day of Week.
*   **Line Chart:** Average Delay Trend over time.
*   **KPI Card:** Overall Average Delay (Target < 10 mins).

### DASHBOARD 5 — Fraud & Risk Analytics
**Data Source:** `fraud_analysis.csv`
*   **Donut Chart:** Cancelled & Refunded Orders vs Regular Orders.
*   **Table:** List of Flagged Transactions (Order ID, Customer ID, Timestamp) for manual review.
*   **Bar Chart:** Fraud Incidents by Time of Day (extracting hour from order_time) to see if fraud spikes at night.
