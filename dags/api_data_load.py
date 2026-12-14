import json
from datetime import datetime, timedelta
from urllib.parse import urljoin

import psycopg
import pydantic
import requests
from airflow import DAG
from airflow.operators.python import PythonOperator
from data_models.user_order_log_model import UserOrderModel
from data_models.user_activity_log_model import UserActivityModel

default_args = {
    'owner': 'airflow',
    'concurrency': 1,
    'retries': 3,
    'retry_delay': timedelta(seconds=10),
}


API_host = 'https://de-start-sprint-etl-airflow-api.de.education-services.ru'

payload = {'limit': '20000000', 'filter': {'date': '2024-09-19'}}

PG_CONNECTION = {
    'dbname': 'playground_etl_20261210_d56f8ff038',
    'user': 'de_etl_20261210_d56f8ff038',
    'host': 'rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net',
    'password': '462521cc727b438c9c5b02272eaea2e8',
    'port': 6432
}


def insert_user_order_log(**kwargs):
    ds =  kwargs['ds']
    payload = {'limit': '20000000', 'filter': {'date': ds}}
    resp = requests.post(urljoin(API_host, 'user_order_log'), data=json.dumps(payload))
    resp.raise_for_status()
    data = resp.json()
    query = f"""INSERT INTO public.user_order_log( uniq_id, date_time, city_id, city_name, customer_id, first_name, last_name, item_id, item_name, quantity, payment_amount)
    VALUES ( %(uniq_id)s, %(date_time)s, %(city_id)s, %(city_name)s, %(customer_id)s, %(first_name)s, %(last_name)s, %(item_id)s, %(item_name)s, %(quantity)s, %(payment_amount)s);"""
    with psycopg.connect(
            **PG_CONNECTION
    ) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserOrderModel(**row)
                cur.execute(query, respmodel.model_dump())
            conn.commit()
            print('committed')


def insert_user_activity_log(**kwargs):
    ds =  kwargs['ds']
    payload = {'limit': '20000000', 'filter': {'date': ds}}
    resp = requests.post(urljoin(API_host, 'user_activity_log'), data=json.dumps(payload))
    resp.raise_for_status()
    data = resp.json()
    query = f"""INSERT INTO public.user_activity_log( uniq_id, date_time, action_id, customer_id, quantity)
    VALUES ( %(uniq_id)s, %(date_time)s, %(action_id)s, %(customer_id)s, %(quantity)s);"""
    with psycopg.connect(
            **PG_CONNECTION
    ) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserActivityModel(**row)
                cur.execute(query, respmodel.model_dump())
            conn.commit()
            print('committed')


with DAG('api_data_load',
         default_args=default_args,
         start_date=datetime(2024, 1, 1),
         catchup=  True,
         schedule_interval=  '@daily',
         max_active_runs=1) as dag:

    order_log = PythonOperator(
        task_id='order_log',
        python_callable=insert_user_order_log,
        provide_context=True
        )

    activity_log = PythonOperator(
        task_id='activity_log',
        python_callable=insert_user_activity_log,
        provide_context=True
        )

    order_log >> activity_log 
