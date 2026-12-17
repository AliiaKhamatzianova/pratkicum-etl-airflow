from datetime import datetime

from airflow.models.dag import DAG
from airflow.operators.bash import BashOperator
from airflow.sensors.external_task_sensor import ExternalTaskSensor

with DAG(
        dag_id="dag_with_sensor",
        schedule="0 0 * * *",
        start_date=datetime(2024, 1, 1),
        end_date=datetime(2024, 1, 5),
        max_active_runs=1,
        catchup=True,
) as dag:
    sensor_task = ExternalTaskSensor(
        task_id='sensor_task',
        external_dag_id='dag_for_sensor',
        external_task_id='task2',
        timeout=60 * 60 * 10,
        poke_interval=60 * 5,
        mode='reschedule',
    )

    task2 = BashOperator(
        task_id="task2",
        bash_command='echo "I am a task after sensor, Woo"',
    )

    sensor_task >> task2