from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.operators.empty import EmptyOperator
from datetime import datetime


def my_python_task(**context):
    print("Hello from PythonOperator!")


with DAG(
    dag_id="example_python_operator",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    run_python_task = PythonOperator(
        task_id="run_python_task",
        python_callable=my_python_task,
    )
    t1 = EmptyOperator(task_id="hello")
    run_python_task >> t1
