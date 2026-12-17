from datetime import datetime

from airflow.models.dag import DAG
from airflow.operators.bash import BashOperator

with DAG(
        dag_id='dag_for_sensor',
        schedule='0 0 * * *',
        start_date=datetime(2024, 1, 1),
        end_date=datetime(2024, 1, 4),
        catchup=True,
) as dag:
    task1 = BashOperator(
        task_id='task1',
        bash_command='echo "I am a first task"',
    )

    task2 = BashOperator(
        task_id='task2',
        bash_command='echo "I am a second task"',
    )

    task1 >> task2