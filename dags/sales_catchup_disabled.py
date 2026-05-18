from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
import time

def process_sales():
   print("Processing sales data without catchup")
   time.sleep(5)

with DAG(
   dag_id="sales_catchup_disabled",
   start_date=datetime(2026, 5, 1),
   schedule="@daily",
   catchup=False,
   tags=["sales", "nocatchup"]
) as dag:

   task1 = PythonOperator(
       task_id="process_sales_task",
       python_callable=process_sales
   )
