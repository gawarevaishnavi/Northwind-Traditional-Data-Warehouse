# Northwind – Traditional Data Warehouse

## Project Overview
This project focuses on building a Traditional Data Warehouse using the Northwind business dataset. It demonstrates data extraction, transformation, loading, database design, and business intelligence reporting.

## Technologies Used
- PostgreSQL
- Python
- Pandas
- SQLAlchemy
- Power BI

## Project Architecture
1. Source Database – PostgreSQL
2. ETL Process – Python Batch ETL
3. Data Warehouse – PostgreSQL
4. Data Visualization – Power BI

## Data Warehouse Design
The project uses a Star Schema consisting of:

**Dimension Tables**
- dim_date
- dim_country
- dim_category

**Fact Table**
- fact_sales

## ETL Process
- Extracted data from the source database.
- Transformed date, country, and category information.
- Generated dimension records.
- Loaded dimension and fact data into the Data Warehouse.

## OLAP Analysis
- Total fact records
- Total quantity and sales
- Country-wise sales analysis
- Country and category-wise sales analysis
- Year and category-based sales analysis

## Project Files
- `etl.py` – Python ETL script
- `star_schema.sql` – Star Schema creation queries
- `olap_queries.sql` – OLAP analysis queries
- `Screenshots/` – Dashboard screenshot

## Dashboard
The project includes a Power BI dashboard for interactive sales analysis.

## Learning Outcomes
- Understanding Traditional Data Warehousing
- Star Schema Design
- Python-based Batch ETL
- SQL Queries and OLAP Operations
- Power BI Dashboard Development

## Conclusion
This project provided practical experience in designing and implementing a Traditional Data Warehouse workflow using PostgreSQL, Python, SQL, and Power BI.
