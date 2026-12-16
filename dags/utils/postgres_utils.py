import psycopg

from airflow.hooks.base import BaseHook


def pg_connect():
    postgres_hook = BaseHook.get_connection('SPRINT_POSTGRES')
    return {'dbname': postgres_hook.schema,
            'user': postgres_hook.login,
            'host': postgres_hook.host,
            'port': postgres_hook.port,
            'password': postgres_hook.password}


def execute_postgres_query(**kwargs):
    query = kwargs['query']
    params = kwargs['params']
    with psycopg.connect(
            **pg_connect()
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)

def execute_postgres_query_with_result(**kwargs):
    query = kwargs['query']
    params = kwargs.get('params')
    with psycopg.connect(
            **pg_connect()
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)
            data = cur.fetchall()
    return data 

def get_sql_query_from_file(sql_file):
    with open(sql_file,'r') as f:
        query = f.read()
    return query 

def execute_postgres_query_batch(**kwargs):
    queries_list = kwargs['queries_list']
    params_list = kwargs.get('params_list')
    with psycopg.connect(
            **pg_connect()
    ) as conn:
        with conn.cursor() as cur:
            for query, params in zip(queries_list, params_list):
                cur.execute(query, params)