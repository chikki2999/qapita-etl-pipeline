# Qapita Client Ops ETL Pipeline

## What this project does
Automates the client operations workflow I built manually during my internship 
at Qapita. Rebuilds that same system using Python and Apache Airflow.

## Tech Stack
- Python, Apache Airflow, Pandas, SQLite, REST API

## Pipeline Architecture
Extract → Transform → Load

1. **Extract** — pulls client task data from API
2. **Transform** — cleans data, flags overdue tasks
3. **Load** — stores clean data in SQLite database

## How to run
```bash
pip install apache-airflow pandas requests
export AIRFLOW_HOME=$(pwd)
airflow db init
airflow standalone
```
Go to http://localhost:8080 and trigger the DAG manually.

## Screenshot
<img width="1600" height="849" alt="image" src="https://github.com/user-attachments/assets/f713ead3-000c-4f50-8eaf-d11703ab6521" />
