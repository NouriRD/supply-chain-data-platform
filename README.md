
# Supply Chain Data Platform

An end-to-end Data Engineering portfolio project built using Databricks, Apache Spark, Delta Lake, Python, and SQL.

This project processes the DataCo Smart Supply Chain dataset and transforms raw operational data into curated, analytics-ready datasets.

## Architecture

Source CSV → Bronze → Silver → Gold → Analytics

### Bronze
- Ingest raw supply chain data.
- Store raw records in Delta format.

### Silver
- Clean and transform source data.
- Standardize data types and date fields.
- Apply data validation and quality rules.

### Gold
- Build curated order-item analytics datasets.
- Calculate shipping durations and delivery indicators.
- Prepare data for business reporting.

## Data Quality and Monitoring

- 11 Silver data quality validation rules.
- Quality Gate to prevent downstream execution when validation fails.
- Historical data quality execution tracking.
- Rule-level results stored in Delta tables.
- Databricks Data Quality dashboard.

## Workflow Orchestration

A Databricks multi-task Workflow orchestrates:

1. Catalog and schema setup.
2. Bronze ingestion.
3. Silver transformation.
4. Silver data quality and monitoring.
5. Gold analytics.

Tasks execute sequentially through configured dependencies.

## Local Python Pipeline

The repository also includes a modular Python pipeline using Pandas:

- CSV ingestion.
- Raw data validation.
- Data transformation and normalization.
- Sensitive-column removal.
- Application logging.
- Automated unit tests.

The local Python pipeline is separate from the Databricks Spark pipeline.

## Technology Stack

- Python
- Pandas
- PySpark
- Apache Spark
- Databricks Free Edition
- Delta Lake
- Unity Catalog
- SQL
- Git
- Pytest

## Project Results

- 180,519 source records processed.
- 3 Medallion layers: Bronze, Silver, and Gold.
- 11 data quality validation rules.
- 0 failed rules in the successful validation run.
- Successful end-to-end Databricks Workflow execution.
- 38 passing local Python tests.

## Repository Structure

```text
supply-chain-project/
├── notebooks/
│   ├── 00_setup_catalog.py
│   ├── 01_bronze_ingestion.py
│   ├── 02_silver_transformation.py
│   ├── 03_silver_data_quality.py
│   └── 04_gold_analytics.py
├── src/
│   ├── ingestion/
│   ├── monitoring/
│   ├── quality/
│   ├── transformations/
│   ├── utils/
│   ├── config.py
│   └── pipeline.py
├── tests/
├── data/
├── resources/
├── README.md
├── requirements.txt
└── .gitignore
```

## Run Local Tests

Create and activate a virtual environment, install dependencies, then run:

```bash
pip install -r requirements.txt
python -m pytest -v
```

## Data Source

DataCo Smart Supply Chain dataset.

Raw datasets are stored locally and excluded from Git version control.

## Project Status

- Databricks Medallion Pipeline: Completed
- Data Quality and Monitoring: Completed
- Workflow Orchestration: Completed
- Local Python Pipeline and Tests: Completed
- GitHub Actions CI: Planned

## Disclaimer

This project is intended for educational and professional portfolio purposes.