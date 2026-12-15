import json
from urllib.parse import urljoin

import psycopg
import requests
from data_models.user_activity_log_model import UserActivityModel
from data_models.user_order_log_model import UserOrderModel
from airflow.models import Variable
from airflow.hooks.base import BaseHook
from utils.postgres_utils import pg_connect


API_host = Variable.get('API_host')

def get_insert_user_order_log(**kwargs):
    ds = kwargs['ds']
    payload = {'limit': '20000000', 'filter': {'date': ds}}
    resp = requests.post(urljoin(API_host, 'user_order_log'), data=json.dumps(payload))
    resp.raise_for_status()
    data = resp.json()
    query = f"""INSERT INTO public.user_order_log(ID, uniq_id, date_time, city_id, city_name, customer_id, first_name, last_name, item_id, item_name, quantity, payment_amount)
    VALUES (%(id)s, %(uniq_id)s, %(date_time)s, %(city_id)s, %(city_name)s, %(customer_id)s, %(first_name)s, %(last_name)s, %(item_id)s, %(item_name)s, %(quantity)s, %(payment_amount)s);"""
    postgres_hook = BaseHook.get_connection('conn_pg')
    conn_params = {
        'dbname': postgres_hook.schema,
        'user': postgres_hook.login,
        'host': postgres_hook.host,
        'port': postgres_hook.port,
        'password': postgres_hook.password
    }
    
    with psycopg.connect(**conn_params) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserOrderModel(**row)
                print(respmodel.model_dump())
                cur.execute(query, respmodel.model_dump())
            conn.commit() 


def get_insert_user_activity_log(**kwargs):
    ds = kwargs['ds']
    payload = {'limit': '20000000', 'filter': {'date': ds}}
    resp = requests.post(urljoin(API_host, 'user_activity_log'), data=json.dumps(payload))
    resp.raise_for_status()
    data = resp.json()
    query = f"""INSERT INTO public.user_activity_log(ID, uniq_id, date_time, action_id, customer_id, quantity)
    VALUES (%(id)s, %(uniq_id)s, %(date_time)s, %(action_id)s, %(customer_id)s, %(quantity)s);"""
    
    postgres_hook = BaseHook.get_connection('conn_pg')
    conn_params = {
        'dbname': postgres_hook.schema,
        'user': postgres_hook.login,
        'host': postgres_hook.host,
        'port': postgres_hook.port,
        'password': postgres_hook.password
    }
    
    with psycopg.connect(**conn_params) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserActivityModel(**row)
                print(respmodel.model_dump())
                cur.execute(query, respmodel.model_dump())
            conn.commit() 