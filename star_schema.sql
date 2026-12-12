CREATE TABLE dim_date (
    date_key INTEGER PRIMARY KEY,
    full_date DATE,
    year INTEGER,
    month INTEGER,
    day INTEGER
);

CREATE TABLE dim_country (
    country_key SERIAL PRIMARY KEY,
    country_name VARCHAR(50) UNIQUE
);

CREATE TABLE dim_category (
    category_key SERIAL PRIMARY KEY,
    category_name VARCHAR(100) UNIQUE
);

CREATE TABLE fact_sales (
    fact_id SERIAL PRIMARY KEY,
    date_key INTEGER REFERENCES dim_date(date_key),
    country_key INTEGER REFERENCES dim_country(country_key),
    category_key INTEGER REFERENCES dim_category(category_key),
    quantity INTEGER,
    sales_amount NUMERIC(12,2)
);

SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
ORDER BY table_name;