import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


DB_PASSWORD = "Password@2026"

source_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=DB_PASSWORD,
    host="localhost",
    port=5432,
    database="northwind_source"
)

dw_url = URL.create(
    drivername="postgresql+psycopg2",
    username="postgres",
    password=DB_PASSWORD,
    host="localhost",
    port=5432,
    database="northwind_dw"
)

source_engine = create_engine(source_url)
dw_engine = create_engine(dw_url)


def run_etl():

    print("Reading source data...")

    df = pd.read_sql(
        "SELECT * FROM order_lines ORDER BY line_id",
        source_engine
    )

    print("Source records:", len(df))

    # Convert order_date
    df["order_date"] = pd.to_datetime(df["order_date"])

    # Generate date key
    df["date_key"] = df["order_date"].dt.strftime("%Y%m%d").astype(int)

    # Prepare Date Dimension
    dates = df[["date_key", "order_date"]].drop_duplicates().copy()

    dates = dates.rename(columns={
        "order_date": "full_date"
    })

    dates["year"] = dates["full_date"].dt.year
    dates["month"] = dates["full_date"].dt.month
    dates["day"] = dates["full_date"].dt.day

    dates = dates[
        ["date_key", "full_date", "year", "month", "day"]
    ]

    # Prepare Country Dimension
    countries = (
        df[["country"]]
        .drop_duplicates()
        .rename(columns={"country": "country_name"})
    )

    # Prepare Category Dimension
    categories = (
        df[["category"]]
        .drop_duplicates()
        .rename(columns={"category": "category_name"})
    )

    # Load data into Data Warehouse
    with dw_engine.begin() as conn:

        print("Clearing old warehouse data...")

        conn.execute(text("""
            TRUNCATE TABLE
                fact_sales,
                dim_date,
                dim_country,
                dim_category
            RESTART IDENTITY CASCADE
        """))

        print("Loading dimensions...")

        dates.to_sql(
            "dim_date", conn,
            if_exists="append",
            index=False
        )

        countries.to_sql(
            "dim_country", conn,
            if_exists="append",
            index=False
        )

        categories.to_sql(
            "dim_category", conn,
            if_exists="append",
            index=False
        )

        # Get generated dimension keys
        country_map = pd.read_sql(
            "SELECT country_key, country_name FROM dim_country",
            conn
        )

        category_map = pd.read_sql(
            "SELECT category_key, category_name FROM dim_category",
            conn
        )

        # Map foreign keys
        df = df.merge(
            country_map,
            on="country_name" if "country_name" in df.columns else None,
            how="left"
        ) if "country_name" in df.columns else df.merge(
            country_map,
            left_on="country",
            right_on="country_name",
            how="left"
        )

        df = df.merge(
            category_map,
            left_on="category",
            right_on="category_name",
            how="left"
        )

        # Prepare Fact Table
        facts = df[
            [
                "date_key",
                "country_key",
                "category_key",
                "quantity",
                "sales_amount"
            ]
        ].copy()

        print("Loading fact table...")

        facts.to_sql(
            "fact_sales",
            conn,
            if_exists="append",
            index=False
        )

    print("\nETL COMPLETED SUCCESSFULLY!")
    print("Source records:", len(df))
    print("Fact records:", len(facts))
    print("Date records:", len(dates))
    print("Country records:", len(countries))
    print("Category records:", len(categories))


if __name__ == "__main__":

    try:
        run_etl()

    except Exception as error:
        print("\nETL FAILED!")
        print("Error:", error)

    finally:
        source_engine.dispose()
        dw_engine.dispose()
