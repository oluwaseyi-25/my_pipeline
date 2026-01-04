from datetime import datetime, timedelta
from airflow import DAG
from docker.types import Mount
from airflow.operators.python import PythonOperator
from airflow.operators.bash import BashOperator
from airflow.providers.docker.operators.docker import DockerOperator
import subprocess

default_args = {
    "owner": "admin",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
}


def run_elt_script():
    script_path = "/opt/airflow/elt/elt_script.py"
    result = subprocess.run(["python", script_path], capture_output=True, text=True)
    if result.returncode != 0:
        raise Exception(f"Script failed with error: {result.stderr}")
    else:
        print(result.stdout)


dag = DAG(
    "elt_and_dbt",
    default_args=default_args,
    description="An ELT workflow with dbt",
    start_date=datetime(2025, 6, 10),
    catchup=False,
)

task_1 = PythonOperator(
    task_id="run_elt_script", python_callable=run_elt_script, dag=dag
)

task_2 = DockerOperator(
    task_id="run_dbt",
    image="ghcr.io/dbt-labs/dbt-postgres:1.4.7",
    command=["run", "--profiles-dir", "/root", "--project-dir", "/dbt"],
    auto_remove="success",
    docker_url="unix://var/run/docker.sock",
    network_mode="my_pipeline_elt_network",
    mounts=[
        Mount(
            source="C:/Dev/data_engineering_course/my_pipeline/dbt/custom_postgres",
            target="/dbt",
            type="bind",
        ),
        Mount(source="C:/Users/XTC/.dbt", target="/root", type="bind"),
    ],
    mount_tmp_dir=False,
    dag=dag,
)

task_1 >> task_2
