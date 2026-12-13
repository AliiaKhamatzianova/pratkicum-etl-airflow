import json
from datetime import timedelta
from urllib.parse import urljoin

import psycopg
import requests
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

default_args = {
    'owner': 'airflow',
    'concurrency': 1,
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

API_host = 'https://de-start-sprint-etl-airflow-api.de.education-services.ru'

payload = {'limit': '2', 'offset': 1, 'filter': {'date': '2024-09-19'}}

PG_CONNECTION = {
    'dbname': 'playground_etl_20261210_d56f8ff038',
    'user': 'de_etl_20261210_d56f8ff038',
    'host': 'rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net',
    'password': '462521cc727b438c9c5b02272eaea2e8',
    'port': 6432
}



def execute_query(query_to_execute, value):
    with psycopg.connect(
            **PG_CONNECTION
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(query_to_execute, [value])


def insert_user_order_log():
    resp = requests.post(urljoin(API_host, 'user_order_log'), data=json.dumps(payload))
    resp.raise_for_status()
    query = f"""INSERT INTO user_order_log(response)
    VALUES (%s)"""
    execute_query(query, resp.text)
    print(resp.text)


def insert_user_activity_log():
    resp = requests.post(urljoin(API_host, 'user_activity_log'), data=json.dumps(payload))
    query = f"""INSERT INTO user_activity_log(response)
    VALUES (%s)"""
    execute_query(query, resp.text)
    print(resp.text)


with DAG(
        dag_id='api_data_load',
        default_args=default_args,
        start_date=days_ago(1),
        max_active_runs=1,
        catchup=False,
        schedule_interval='@daily',
        tags=['API', 'Postgres']
) as dag:
    user_order_task = PythonOperator(
        task_id='user_order_task',
        python_callable=insert_user_order_log
    )

    user_activity_task = PythonOperator(
        task_id='user_activity_task',
        python_callable=insert_user_activity_log
    )

    user_order_task >> user_activity_task
