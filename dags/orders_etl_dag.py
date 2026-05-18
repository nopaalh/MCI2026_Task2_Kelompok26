from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'kelompok26',
    'depends_on_past': False,
    'start_date': datetime(2026, 5, 18),
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def extract_data():
    # TODO: Fetch data from http://96.9.212.102:8000/orders
    pass

def load_to_clickhouse():
    # TODO: Load data to ClickHouse
    pass

with DAG(
    'orders_etl_dag',
    default_args=default_args,
    description='ETL DAG for Orders Dataset to ClickHouse',
    schedule_interval=timedelta(days=1),
    catchup=False
) as dag:

    extract_task = PythonOperator(
        task_id='extract_data',
        python_callable=extract_data,
    )

    load_task = PythonOperator(
        task_id='load_to_clickhouse',
        python_callable=load_to_clickhouse,
    )

    extract_task >> load_task
