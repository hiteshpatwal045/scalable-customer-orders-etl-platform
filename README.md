# Customer Orders ETL Pipeline

## Goal
A re-runnable pipeline that turns raw customer order CSVs (millions of rows)
into clean, analysis-ready rows in MySQL, with every rejected record explained.

## Scope
In: chunked CSV read, 8 validation rules, rejects file with reasons,
    Order_Amount and Customer_Segment, batch load to MySQL, audit table,
    logging, tests, Docker, CI.
Out: scheduling (Airflow), cloud deployment, dashboards, streaming.

## Data
Synthetic data with the assignment schema (1M to 10M rows) and known defects.
Later: one real Kaggle dataset.

## Tech
Python, pandas, MySQL, pytest, Docker, GitHub Actions.

## Risks
- Duplicates across chunks are missed by a per-chunk check
- Slow loads at 10M rows
- Memory growth with file size
- Secrets committed to Git