\# Banking ETL Platform



An end-to-end data engineering project that simulates a banking data platform, processing raw transactional data into a structured analytical warehouse.



\## Project Objectives



Build a production-style ETL pipeline demonstrating:



\- Multi-format ingestion (CSV, JSONL, PostgreSQL).

\- Raw data storage in Amazon S3.

\- PostgreSQL-based staging and data transformation.

\- Data validation and quarantine handling.

\- Dimensional data warehousing.

\- Slowly Changing Dimensions (SCD Type 1 and Type 2).

\- Incremental and idempotent data processing.

\- Financial reconciliation and data quality checks.

\- Pipeline orchestration, auditing, and automated testing.



\## Architecture



\*\*Source Systems → Raw Storage → Staging → Data Warehouse → Analytics\*\*



\## Technology Stack



\- Python

\- PostgreSQL

\- SQL

\- Amazon S3

\- Docker

\- Git



\## Project Status



In development.



\## Repository Structure



```text

bank-etl-platform/

├── docs/

├── scripts/

├── sql/

├── src/

│   └── banketl/

├── tests/

├── .gitignore

├── PROGRESS.md

├── README.md

└── requirements.txt

```



\## Goal



Build a reliable, testable, incremental banking ETL platform with production-style engineering practices.

