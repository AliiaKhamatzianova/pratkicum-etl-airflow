from datetime import datetime

from airflow.models.dag import DAG
from airflow.operators.bash import BashOperator

with DAG(
        dag_id='dag_for_trigger',
        schedule='0 0 * * *',
        start_date=datetime(2024, 1, 1),
        max_active_runs=1,
        catchup=False,
) as dag:
    task1 = BashOperator(
        task_id='task1',
        bash_command='echo "Todays date is {{ ds }}"',
    )

    task1