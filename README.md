# Data Engineering ELT Pipeline

A comprehensive Extract, Load, Transform (ELT) data pipeline built with Apache Airflow, dbt, and PostgreSQL. This project demonstrates modern data engineering practices with containerized orchestration, data transformation, and quality testing.

> **Based on**: freeCodeCamp Data Engineering Tutorial Project 

## Architecture Overview

This is a full-stack data pipeline featuring:

- **Apache Airflow**: Workflow orchestration with DAG-based scheduling and monitoring
- **dbt (data build tool)**: SQL-based transformation framework with testing and documentation
- **PostgreSQL**: Source and target data warehouse
- **Docker Compose**: Multi-service containerized environment
- **Python ELT Scripts**: Custom extraction and loading logic

```
┌─────────────────┐         ┌──────────────┐         ┌──────────────┐
│ Source Database │────────▶│  ELT Process │────────▶│   Postgres   │
│   (init.sql)    │         │  (Airflow)   │         │  Data Store  │
└─────────────────┘         └──────────────┘         └──────────────┘
                                                             │
                                                             ▼
                                                    ┌──────────────┐
                                                    │  dbt Models  │
                                                    │ & Tests      │
                                                    └──────────────┘
```

## Project Structure

### Core Components

**Airflow** (`airflow/`)
- `dags/elt_dag.py`: Main DAG orchestrating the ELT workflow
- `airflow.cfg`: Airflow configuration and settings
- `scripts/create_user.py`: User initialization script
- `postgres/airflow_init.sql`: Database schema setup

**ELT Layer** (`elt/`)
- `elt_script.py`: Main extraction and load logic
- `Dockerfile`: Python environment with PostgreSQL client and cron support
- `start.sh`: Container initialization and scheduling

**dbt Transformation** (`dbt/custom_postgres/`)
- `models/example/`: SQL transformation models
  - `sources.yml` & `schema.yml`: Data source and model definitions
  - `films.sql`, `actors.sql`, `film_actors.sql`: Core transformation queries
  - `film_ratings.sql`: Aggregation model with analytics
  - `film_ratings_macro.sql`: Reusable transformation macros
  - `specific_movie.sql`: Targeted query examples
- `tests/`: Data quality tests
- `macros/`: Reusable Jinja2 template logic

**Database Initialization** (`source_db_init/`)
- `init.sql`: Source database schema and seed data

### Infrastructure

- `docker-compose.yaml`: Multi-container orchestration (Airflow, PostgreSQL, ELT services)
- `Dockerfile`: Root-level container configuration
- `.gitignore`: Configured for data engineering artifacts

## Key Features

- **Scheduled Orchestration**: Apache Airflow manages workflow scheduling, dependencies, and monitoring
- **Data Transformation**: dbt provides version-controlled SQL models with automatic documentation generation
- **Data Quality**: Built-in dbt testing framework validates data integrity and business logic
- **Containerization**: Docker Compose ensures consistent environments across development, testing, and production
- **Macro Support**: Reusable SQL macros for common transformation patterns
- **Source Definitions**: Explicit data source management with schema documentation

## Getting Started

### Prerequisites

- Docker & Docker Compose
- Python 3.12+ (for local dbt development)
- 2GB+ available disk space

### Setup & Execution

1. **Start all services**:
    ```bash
    docker-compose up
    ```
    This launches:
    - Airflow scheduler and webserver (http://localhost:8080)
    - PostgreSQL database (port 5432)
    - ELT container with scheduled jobs

2. **Access Airflow UI**:
    - Navigate to `http://localhost:8080`
    - Monitor DAG execution and view logs

3. **Run dbt transformations** (inside dbt container or local environment):
    ```bash
    dbt run        # Execute all models
    dbt test       # Run data quality tests
    dbt docs serve # Generate and serve documentation
    ```

4. **Initialize source data**:
    - The `source_db_init/init.sql` is automatically executed on first PostgreSQL startup
    - Contains schema definitions and seed data

## Configuration

### Airflow
- Edit `airflow/airflow.cfg` for executor settings, pool sizes, and DAG defaults
- Modify `airflow/dags/elt_dag.py` to adjust task scheduling and dependencies
- User credentials configured via `airflow/simple_auth_manager_passwords.json.generated`

### dbt
- Update `dbt/custom_postgres/dbt_project.yml` for model paths, seed locations, and execution settings
- Define transformations in `dbt/custom_postgres/models/` as `.sql` files
- Add tests in `dbt/custom_postgres/tests/` for validation

### ELT Scheduling
- Default cron schedule: `0 3 * * *` (daily at 3:00 AM)
- Modify in `elt/Dockerfile` to change frequency

## Development Workflow

1. **Create new transformation models**: Add `.sql` files to `dbt/custom_postgres/models/`
2. **Add data tests**: Create tests in `dbt/custom_postgres/tests/` to validate assumptions
3. **Define macros**: Build reusable logic in `dbt/custom_postgres/macros/`
4. **Configure sources**: Update `dbt/custom_postgres/models/example/sources.yml` for new data sources
5. **Schedule workflows**: Add tasks to `airflow/dags/elt_dag.py` for orchestration

## Dependencies

### Core
- Apache Airflow 2.x
- dbt-core 1.9.x with dbt-postgres adapter
- PostgreSQL 12+

### Python Packages
- psycopg2: PostgreSQL connectivity
- Jinja2: Template engine for dbt macros
- pydantic: Data validation

### System
- Docker & Docker Compose
- cron (for ELT scheduling within containers)
- PostgreSQL client tools

## Troubleshooting

**Airflow won't start**: Check port 8080 availability and verify `docker-compose.yaml` volumes are accessible.

**dbt tests failing**: Verify source database has been initialized with `source_db_init/init.sql` and data is loaded.

**ELT script not running**: Check ELT container logs for cron scheduling issues; verify `start.sh` has execute permissions.

**PostgreSQL connection errors**: Ensure PostgreSQL service is healthy with `docker-compose ps` and check port 5432 is exposed.
