from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
   "owner": "data-platform-team",
   "retries": 2,
   "retry_delay": timedelta(minutes=2)
}

def process_pipeline():
   print("Running governed retail sales pipeline from different branch")

with DAG(
   dag_id="governance_sales_pipeline",
   start_date=datetime(2026, 5, 1),
   schedule="@daily",
   catchup=False,
   default_args=default_args,
   description="Governed sales pipeline DAG",
   tags=["governance", "sales", "retail"]
) as dag:

   task1 = PythonOperator(
       task_id="sales_processing_task",
       python_callable=process_pipeline
   )
