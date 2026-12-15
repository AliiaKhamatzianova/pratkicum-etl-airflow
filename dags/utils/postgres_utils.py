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