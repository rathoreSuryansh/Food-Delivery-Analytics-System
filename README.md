# Food Delivery Analytics and Intelligence Platform

An end-to-end data engineering and business intelligence system that simulates, stores, and analyzes transactional operations for a large-scale food delivery application.

This project covers the full data lifecycle: programmatically generating realistic transactional data, loading it into a normalized MySQL relational database via a custom Python ETL pipeline, executing complex SQL analytics, and visualizing aggregated metrics inside a multi-page Power BI dashboard.


---

## Data Source and Integration

The foundational data for this system originated from four separate, flat datasets obtained from Kaggle. Because the raw files were disconnected, lacked relationships, and contained operational data gaps, a data integration and normalization process was conducted.

Using Python (pandas) and SQL:
- The flat datasets were mapped, cleaned, and normalized to create a structured 10-table relational schema.
- Custom integration scripts resolved foreign key discrepancies and resolved key overlaps between restaurants, customers, and orders.


---
## System Architecture

The pipeline consists of four major phases:

1. **Data Engineering (Python):** Programmatically generating 100,000+ transactional records with realistic business events (weekend spikes, peak hour surges, cancellation rates, and driver delays) using pandas and Faker.
2. **Relational Database (MySQL):** Designing a highly normalized, relational schema across 10 core tables with primary keys, foreign keys, constraints, and indexes.
3. **Analytical Queries (SQL):** Running advanced CTEs, window functions, and views directly on the database to perform analytical heavy lifting.
4. **Business Intelligence (Power BI):** Exporting clean, pre-aggregated database views into flat CSV files (datamarts) and visualizing insights in a custom-designed dark theme portfolio.

---

## Dashboard Walkthrough


![Dashboard Walkthrough](screenshots/dashboard_walkthrough.gif)

---

## Technical Stack

- **Language:** Python (pandas, Faker, NumPy, SQLAlchemy)
- **Database:** MySQL
- **Orchestration:** Custom pipeline execution
- **Visualization:** Power BI Desktop

---

## Relational Database Schema

The relational schema is normalized to 3NF to maintain referential integrity. Core tables include:

- **cities:** Regional operations and density.
- **customers:** User demographics and loyalty tier classifications.
- **restaurants:** Cuisines, geolocations, and ratings.
- **coupons:** Promotional discounts and usage tracking.
- **drivers:** Vehicle types and delivery ratings.
- **orders:** Transactional headers (times, status, amounts).
- **order_items:** Item-level order breakdowns.
- **menu_items:** Pricing, dishes, and culinary categories.
- **payments:** Methods and gateway transaction statuses.
- **deliveries:** Actual vs. expected tracking, delay metrics, and driver assignments.

Custom indexes were added to optimize query execution on foreign key joins and order timestamp ranges, reducing analytical query execution times by over 60 percent.

---

## Advanced Analytical Queries

Instead of forcing Power BI to perform complex calculations on millions of rows, the analytical heavy lifting is done directly in the database using advanced SQL. The queries cover:

1. **Customer Cohort LTV:** Analyzing long-term value and order frequency grouped by loyalty tiers.
2. **Operational Efficiency:** Identifying delivery delay trends by city and day of the week.
3. **Restaurant Ranking:** Dynamic performance tiering of restaurants based on volume and average rating.
4. **Fraud Risk Auditing:** Identifying high-risk cancellation patterns (e.g., cancelled orders that were erroneously refunded).

---

## File Structure

- `/python`: ETL pipeline scripts, data generator, and database loader.
- `/sql`: Schema definitions, view queries, procedures, indexes, and analytical queries.
- `/powerbi`: Raw .pbix visual dashboard files and the exported CSV datamarts.
