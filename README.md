Economic Data ETL Pipeline (Python & SQL)

An automated Extract, Transform, and Load (ETL) pipeline built with Python and SQLite to collect, clean, and analyze historical macroeconomic data for Pakistan.

Overview

Raw economic indicators often arrive across separate series with missing entries and inconsistent formatting. This pipeline automates data ingestion from public World Bank series, applies transformations, loads the structured records into a relational SQL database, and runs analytical SQL queries.

Pipeline Architecture

• Extract: Pulls annual Consumer Price Index (CPI) inflation, GDP growth, and unemployment rates using the World Bank data reader API.
• Transform: Cleans schemas, handles missing observations, standardizes numeric precision, and generates a binary indicator for high-inflation regimes.
• Load: Writes the transformed table (macro_indicators) into a local SQLite relational database (pakistan_economy.db).
• Analyze: Executes SQL aggregation queries (GROUP BY, AVG, SUM) to summarize decade-level trends and peak inflation years.

How to Run

1. Install dependencies:
pip install pandas pandas-datareader
2. Open economic_etl_pipeline.ipynb in Jupyter Notebook or Google Colab and run all cells.
