from datetime import timedelta

import psycopg
from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.utils.dates import days_ago

default_args = {
    'owner': 'airflow',
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

PG_CONNECTION = {
    'dbname': 'playground_etl_20261210_d56f8ff038',
    'user': 'de_etl_20261210_d56f8ff038',
    'host': 'rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net',
    'password': '462521cc727b438c9c5b02272eaea2e8',
    'port': 6432
}

query_to_execute = """
CREATE TABLE public.user_activity_log(
   ID                 BIGINT PRIMARY KEY GENERATED ALWAYS AS IDENTITY NOT NULL,
   uniq_id            VARCHAR,  
   date_time          TIMESTAMP,
   action_id          INTEGER,
   customer_id        BIGINT,
   quantity           INTEGER 
);

CREATE TABLE public.user_order_log(
   ID                 BIGINT PRIMARY KEY GENERATED ALWAYS AS IDENTITY NOT NULL,
   uniq_id            VARCHAR,  
   date_time          TIMESTAMP,
   city_id            INTEGER,
   city_name          VARCHAR,
   customer_id        BIGINT ,
   first_name         VARCHAR,
   last_name          VARCHAR,
   item_id            INTEGER,
   item_name          VARCHAR,
   quantity           INTEGER ,
   payment_amount     NUMERIC(14,2)
); 
"""


def execute_query():
    with psycopg.connect(**PG_CONNECTION) as conn:
        with conn.cursor() as cur:
            cur.execute(query_to_execute)
            conn.commit() 


with DAG(
    dag_id='db_migrator',
    default_args=default_args,
    start_date=days_ago(1),
    max_active_runs=1,
    catchup=False,
    schedule_interval='@once',
    tags=['Postgres']
) as dag:
    db_task = PythonOperator(
        task_id='db_task',
        python_callable=execute_query
    )

    db_task
