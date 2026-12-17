from datetime import datetime

from airflow.datasets import Dataset
from airflow.models.dag import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator

example_dataset = Dataset(
    "postgres://playground_etl_20261210_d56f8ff038.public.test_dataset")

with DAG(
        dag_id="dataset_dag",
        schedule=[example_dataset],
        start_date=datetime(2024, 1, 1),
        max_active_runs=1,
        catchup=False,
) as dag:
    pg_task = SQLExecuteQueryOperator(
        task_id="pg_task",
        conn_id="conn_pg",
        sql="""
              SELECT *
              FROM public.test_dataset
                """,
        return_last=True,
    )

    pg_task

with DAG(
        dag_id="inserter_dag",
        schedule="@once",
        start_date=datetime(2024, 1, 1),
        max_active_runs=1,
        catchup=False,
) as dag:
    pg_task = SQLExecuteQueryOperator(
        task_id="pg_task",
        conn_id="conn_pg",
        sql="""
              INSERT INTO public.test_dataset
              VALUES (11, 'Барабанные палочки')
                """,
        return_last=True,
        outlets=[example_dataset]
    )

    pg_task