from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
sys.path.insert(0, '/opt/airflow/scripts')

from extract import extract_from_minio
from clean import clean_and_preprocess
from transform import transform_and_aggregate
from load import load_to_postgres

default_args = {
    'owner': 'data_engineer',
    'depends_on_past': False,
    'start_date': datetime(2024, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

dag = DAG(
    'bigdata_pipeline',
    default_args=default_args,
    description='Complete Big Data ETL Pipeline: MinIO -> Airflow -> PostgreSQL',
    schedule_interval='@daily',
    catchup=False,
    tags=['bigdata', 'etl', 'pipeline']
)

# Task 1: Extract
extract_task = PythonOperator(
    task_id='extract_from_minio',
    python_callable=extract_from_minio,
    dag=dag,
)

# Task 2: Clean
clean_task = PythonOperator(
    task_id='clean_and_preprocess',
    python_callable=clean_and_preprocess,
    dag=dag,
)

# Task 3: Transform
transform_task = PythonOperator(
    task_id='transform_and_aggregate',
    python_callable=transform_and_aggregate,
    dag=dag,
)

# Task 4: Load
load_task = PythonOperator(
    task_id='load_to_postgres',
    python_callable=load_to_postgres,
    dag=dag,
)

# Define task dependencies
extract_task >> clean_task >> transform_task >> load_task