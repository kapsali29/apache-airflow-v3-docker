from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator
from src.builder import IMAGES, build_image

with DAG(
    dag_id="build_docker_images",
    start_date=datetime(2025, 11, 12),
    schedule=None,
    catchup=False,
    default_args={
        "owner": "airflow",
        "retries": 1,
    },
) as dag:
    build_tasks = []

    for img in IMAGES:
        task = PythonOperator(
            task_id=f"build_{img['name'].replace('/', '_').replace(':', '_')}",
            python_callable=build_image,
            op_kwargs={"image_config": img},
        )
        build_tasks.append(task)
