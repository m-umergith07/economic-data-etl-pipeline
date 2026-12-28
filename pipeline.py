import sqlite3
import pandas as pd
from pandas_datareader import wb

INDICATORS = {
    "FP.CPI.TOTL.ZG": "inflation_rate",
    "NY.GDP.MKTP.KD.ZG": "gdp_growth",
    "SL.UEM.TOTL.ZS": "unemployment_rate",
}


def extract_data(country="PAK", start_year=1995, end_year=2025):
    """Fetch macroeconomic indicators from the World Bank API."""
    raw_df = wb.download(
        indicator=list(INDICATORS.keys()),
        country=country,
        start=start_year,
        end=end_year,
    )
    return raw_df


def transform_data(raw_df):
    """Clean schema, handle missing entries, and engineer regime flags."""
    df = raw_df.reset_index().rename(columns={"year": "year", **INDICATORS})
    df["year"] = df["year"].astype(int)
    df = df.drop(columns=["country"]).sort_values("year").reset_index(drop=True)
    df = df.ffill().dropna().round(2)
    df["high_inflation_flag"] = (df["inflation_rate"] > 10.0).astype(int)
    return df


def load_to_sqlite(df, db_path="pakistan_economy.db", table_name="macro_indicators"):
    """Load cleaned DataFrame into a relational SQLite database."""
    with sqlite3.connect(db_path) as conn:
        df.to_sql(table_name, conn, if_exists="replace", index=False)


def run_analytics(db_path="pakistan_economy.db"):
    """Execute summary SQL queries against the loaded database."""
    query = """
    SELECT 
        (year / 10) * 10 AS decade,
        COUNT(*) AS years_recorded,
        ROUND(AVG(inflation_rate), 2) AS avg_inflation,
        ROUND(AVG(gdp_growth), 2) AS avg_gdp_growth,
        SUM(high_inflation_flag) AS high_inflation_years
    FROM macro_indicators
    GROUP BY decade
    ORDER BY decade;
    """
    with sqlite3.connect(db_path) as conn:
        summary = pd.read_sql_query(query, conn)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    print("Running Pakistan Macroeconomic ETL Pipeline...")
    raw = extract_data()
    cleaned = transform_data(raw)
    load_to_sqlite(cleaned)
    print(f"Loaded {len(cleaned)} records into pakistan_economy.db\n")
    run_analytics()
