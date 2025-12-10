from datetime import datetime

from airflow import DAG
from airflow.operators.empty import EmptyOperator


with DAG(
    dag_id="test_simple_dag",
    start_date=datetime(2024, 1, 1),
    schedule=None,
    catchup=False,
) as dag:
    t1 = EmptyOperator(task_id="hello")
    t2 = EmptyOperator(task_id="hellohey")
    t1 >> t2
