from datetime import datetime

from airflow.models.dag import DAG
from airflow.operators.trigger_dagrun import TriggerDagRunOperator

with DAG(
        dag_id="dag_with_trigger",
        schedule="0 0 * * *",
        start_date=datetime(2024, 1, 5),
        end_date=datetime(2024, 1, 8),
        max_active_runs=1,
        catchup=True,
) as dag:
    trigger_task = TriggerDagRunOperator(
        task_id='trigger_task',
        trigger_dag_id='dag_for_trigger',
        execution_date='{{ ds }}',
    )

    trigger_task