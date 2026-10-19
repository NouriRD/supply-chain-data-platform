# Logistics & Supply Chain Data Platform

## Overview
A Data Engineering portfolio project built around the DataCo Smart Supply Chain dataset. The goal is to develop a reliable data pipeline that transforms raw supply chain data into analytics-ready datasets.

## Objectives
- Ingest raw supply chain data.
- Implement a Medallion Lakehouse architecture.
- Apply data quality and transformation rules.
- Build analytical data models with dbt.
- Automate workflows and validate changes through CI/CD.

## Technology Stack
- Python
- Pandas
- PySpark
- Databricks Free Edition
- Delta Lake
- dbt
- Git and GitHub Actions

## Architecture
Source CSV → Bronze → Silver → Gold → Analytics

## Project Status
- Phase 1: Data Discovery — Completed
- Phase 2: Project Setup & Configuration — In progress
- Phase 3: Databricks Lakehouse Pipeline — Planned
- Phase 4: dbt Data Modeling — Planned
- Phase 5: Workflows and CI/CD — Planned

## Data Source
DataCo Smart Supply Chain dataset. The raw data files are kept locally and are excluded from Git version control.

## Data Quality Findings
- 180,519 rows and 53 original columns.
- 65,752 unique orders.
- No fully duplicated rows.
- `Product Description` is entirely missing.
- `Order Zipcode` has a high proportion of missing values.
- Shipping duration validation confirmed the calendar-day calculation against the recorded shipping duration.

## Disclaimer
This project is for educational and portfolio purposes.