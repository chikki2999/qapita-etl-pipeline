from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import pandas as pd
import requests
import sqlite3

def extract():
    url = "https://jsonplaceholder.typicode.com/todos"
    data = requests.get(url).json()
    return data

def transform(ti):
    data = ti.xcom_pull(task_ids='extract_task')
    df = pd.DataFrame(data)
    df['overdue'] = df['completed'] == False
    return df.to_json()

def load(ti):
    df = pd.read_json(ti.xcom_pull(task_ids='transform_task'))
    conn = sqlite3.connect('tasks.db')
    df.to_sql('tasks', conn, if_exists='replace', index=False)
    conn.close()

with DAG(
    dag_id='qapita_client_ops_pipeline',
    start_date=datetime(2024, 1, 1),
    schedule_interval='@daily',
    catchup=False
) as dag:

    extract_task = PythonOperator(
        task_id='extract_task',
        python_callable=extract
    )

    transform_task = PythonOperator(
        task_id='transform_task',
        python_callable=transform
    )

    load_task = PythonOperator(
        task_id='load_task',
        python_callable=load
    )

    extract_task >> transform_task >> load_task
