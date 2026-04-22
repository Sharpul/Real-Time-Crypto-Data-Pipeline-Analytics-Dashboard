from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import subprocess

def run_batch():
    subprocess.run(["python", "app/batch_job.py"])

with DAG(
    dag_id="crypto_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False
) as dag:

    batch_task = PythonOperator(
        task_id="run_batch_job",
        python_callable=run_batch
    )