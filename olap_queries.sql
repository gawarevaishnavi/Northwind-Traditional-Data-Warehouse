-- 1. Total Fact Records
SELECT COUNT(*) AS total_fact_records
FROM fact_sales;


-- 2. Total Quantity and Sales
SELECT
    SUM(quantity) AS total_quantity,
    SUM(sales_amount) AS total_sales
FROM fact_sales;


-- 3. Country-wise Total Sales
SELECT
    c.country_name,
    SUM(f.sales_amount) AS total_sales
FROM fact_sales f
JOIN dim_country c
ON f.country_key = c.country_key
GROUP BY c.country_name
ORDER BY total_sales DESC;


-- 4. Country and Category-wise Sales
SELECT
    c.country_name,
    cat.category_name,
    SUM(f.sales_amount) AS total_sales
FROM fact_sales f
JOIN dim_country c
ON f.country_key = c.country_key
JOIN dim_category cat
ON f.category_key = cat.category_key
GROUP BY c.country_name, cat.category_name
ORDER BY c.country_name, total_sales DESC;


-- 5. Year-wise and Category-wise Sales Analysis
SELECT
    c.country_name,
    SUM(f.sales_amount) AS total_sales
FROM fact_sales f
JOIN dim_country c
ON f.country_key = c.country_key
JOIN dim_date d
ON f.date_key = d.date_key
JOIN dim_category cat
ON f.category_key = cat.category_key
WHERE d.year = 1997
AND cat.category_name = 'Beverages'
GROUP BY c.country_name
ORDER BY total_sales DESC;