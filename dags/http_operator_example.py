import json
from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.http.operators.http import HttpOperator

default_args = {
    'owner': 'airflow',
    'concurrency': 1,
    'retries': 3,
    'retry_delay': timedelta(seconds=10),
}


def print_user_order_log(**kwargs):
    task_instance = kwargs['ti']
    data = task_instance.xcom_pull(task_ids='order_log_query', key='return_value')
    print(data)


with DAG('http_operator_example',
         default_args=default_args,
         start_date=datetime(2024, 9, 10),
         schedule_interval='@daily',
         catchup=True,
         max_active_runs=1) as dag:
    order_log_query = HttpOperator(
        task_id='order_log_query',
        http_conn_id='api_conn',
        endpoint='user_order_log',
        method='POST',
        data=json.dumps({'limit': '20000000', 'filter': {'date': '{{ ds }}'}}),
        headers={'Content-Type': 'application/json'},
        log_response=True)

    activity_log_query = HttpOperator(
        task_id='activity_log_query',
        http_conn_id='api_conn',
        endpoint='user_activity_log',
        method='POST',
        data=json.dumps({'limit': '20000000', 'filter': {'date': '{{ ds }}'}}),
        headers={'Content-Type': 'application/json'},
        log_response=True)

    print_orders = PythonOperator(
        task_id='print_orders',
        python_callable=print_user_order_log,
        provide_context=True)

    order_log_query >> print_orders >> activity_log_query