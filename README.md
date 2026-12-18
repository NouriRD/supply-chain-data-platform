# Supply Chain Data Platform

An end-to-end Supply Chain Data Engineering platform built with **Databricks, Apache Spark, Delta Lake, PySpark, Python, and SQL**.

The project implements a Lakehouse architecture using the Medallion pattern (Bronze, Silver, Gold), automated data quality validation, a local Python data pipeline, and CI/CD deployment automation using GitHub Actions and Databricks Asset Bundles.

## Architecture Overview

![Supply Chain Architecture](docs/images/architecture.png)

## Project Highlights

- **180,519 source records** processed from the DataCo Supply Chain dataset.
- Medallion Architecture: Bronze, Silver, and Gold.
- Unity Catalog for data organization and governance.
- Delta Lake tables and PySpark transformations.
- 11 automated Data Quality validation rules.
- Data Quality monitoring tables.
- Local Python pipeline with 38 passing automated tests.
- GitHub Actions CI for automated testing and Python syntax validation.
- GitHub Actions CD for Databricks Asset Bundle validation and deployment.

## Technology Stack

| Category | Technologies |
|---|---|
| Cloud Data Platform | Databricks |
| Processing | Apache Spark, PySpark |
| Storage | Delta Lake |
| Data Architecture | Medallion Architecture |
| Catalog and Governance | Unity Catalog |
| Query Language | SQL |
| Programming | Python |
| Data Quality | Custom validation framework |
| Testing | Pytest |
| CI/CD | GitHub Actions |
| Deployment | Databricks Asset Bundles |
| Version Control | Git, GitHub |

## Data Architecture

The platform follows the Medallion Architecture, separating data processing into three main layers.

### 1. Bronze Layer – Raw Data

- Ingests the original Supply Chain dataset.
- Preserves the source data for traceability.
- Stores raw records in Delta format.

### 2. Silver Layer – Cleaned and Validated Data

- Cleans and standardizes source records.
- Applies data transformation rules.
- Handles data quality checks.
- Produces a reliable dataset for analytical processing.

### 3. Gold Layer – Analytics and Business Insights

- Creates analytical data models.
- Organizes business-ready datasets.
- Supports supply chain reporting and analysis.

## Databricks Workflow

The Databricks pipeline is organized into five dependent tasks:

| Task | Description |
|---|---|
| `00_setup_catalog` | Creates and prepares the catalog and schemas |
| `01_bronze_ingestion` | Loads source data into Bronze |
| `02_silver_transformation` | Cleans and transforms the data |
| `03_silver_data_quality` | Executes data quality validations |
| `04_gold_analytics` | Builds analytical Gold datasets |

![Databricks Workflow](docs/images/databricks_workflow.png)

## Data Quality and Monitoring

The project includes a custom Data Quality framework with 11 validation rules.

The framework validates data integrity and tracks quality results through monitoring tables.

Key capabilities:
- Automated validation rules.
- Data quality execution results.
- Quality monitoring metrics.
- Validation status tracking.

![Data Quality Dashboard](docs/images/data_quality_dashboard_1.png)
![Data Quality Dashboard](docs/images/data_quality_dashboard_2.png)
![Data Quality Dashboard](docs/images/data_quality_dashboard_3.png)

## Local Python Data Pipeline

Alongside the Databricks implementation, the project includes a local Python pipeline.

It provides:
- Data ingestion and processing logic.
- Data validation and transformation.
- Automated unit and integration testing.
- A maintainable modular Python codebase.

**Test results:** 38 passing tests.

## CI/CD and Deployment Automation

The project implements automated CI/CD using GitHub Actions and Databricks Asset Bundles.

### Continuous Integration (CI)

Triggered by pushes and pull requests targeting the `main` branch.

The CI workflow:
1. Checks out the repository.
2. Sets up Python 3.13.
3. Installs project dependencies.
4. Executes the Pytest test suite.
5. Validates Python syntax using `compileall`.

### Continuous Deployment (CD)

Triggered after a successful CI run for a push to `main`.

The CD workflow:
1. Checks out the exact commit tested by CI.
2. Installs the Databricks CLI.
3. Validates the Databricks Asset Bundle.
4. Deploys the bundle to the Databricks development workspace.

Deployment credentials are securely stored as GitHub Actions Secrets.

![GitHub Actions CI/CD](docs/images/github_actions_ci_cd.png)

### Deployment Configuration

The deployment is managed through:

- `databricks.yml`
- `dab_import/resources/`
- `dab_import/src/`

Databricks Asset Bundles manage the development deployment and the Databricks job resource.

**Note:** Deployment and workflow execution are separate operations. The CD workflow deploys the job configuration; it does not automatically execute the data pipeline.

## Repository Structure

```text
supply-chain-project/
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
│
├── dab_import/
│   ├── resources/
│   └── src/
│
├── docs/
│   ├── images/
│   │   ├── architecture.png
│   │   ├── databricks_workflow.png
│   │   ├── data_quality_dashboard.png
│   │   └── github_actions_ci_cd.png
│   └── architecture.md
│
├── notebooks/
├── src/
├── tests/
├── databricks.yml
├── requirements.txt
├── README.md
└── .gitignore
```

## Getting Started

### Prerequisites

- Python 3.13
- Git
- Databricks workspace
- Databricks CLI
- Databricks authentication configured
- Access to the source dataset

### Clone the Repository

```bash
git clone https://github.com/NouriRD/supply-chain-data-platform.git

cd supply-chain-data-platform
```

### Set Up Python Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

### Run Python Tests

```bash
python -m pytest -v
```

### Validate the Databricks Bundle

```bash
databricks bundle validate --target dev
```

### Deploy to Databricks

After configuring Databricks authentication and the development target:

```bash
databricks bundle deploy --target dev
```

**Important:** The source dataset and Databricks workspace configuration must be prepared before executing the complete Databricks pipeline.

## Key Results

| Metric | Result |
|---|---:|
| Source records | 180,519 |
| Python automated tests | 38 passed |
| Data Quality rules | 11 |
| Databricks workflow tasks | 5 |
| Architecture | Bronze / Silver / Gold |
| CI/CD | GitHub Actions |

## Future Improvements

- Advanced data observability and alerting.
- Schema drift and freshness monitoring.
- Enhanced governance and lineage with Unity Catalog.
- Additional automated data quality tests.
- Production deployment strategy.

## Author

**Noureddine Rida**

Data Engineering | Databricks | Apache Spark | PySpark | SQL | Python

GitHub: https://github.com/NouriRD

---

*This project was developed as a hands-on Data Engineering portfolio project to demonstrate Lakehouse architecture, data processing, data quality engineering, automated testing, and deployment practices.*