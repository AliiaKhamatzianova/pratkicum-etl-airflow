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

PG_CONNECTION = {
    'dbname': 'playground_etl_20261210_d56f8ff038',
    'user': 'de_etl_20261210_d56f8ff038',
    'host': 'rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net',
    'password': '462521cc727b438c9c5b02272eaea2e8',
    'port': 6432
}


def insert_user_order_log(**kwargs):
    ds = kwargs['ds']
    payload = {'limit': '20000000', 'filter': {'date': ds}}
    resp = requests.post(urljoin(API_host, 'user_order_log'), data=json.dumps(payload))
    resp.raise_for_status()
    data = resp.json()
    
    query = f"""INSERT INTO public.user_order_log(uniq_id, date_time, city_id, city_name, customer_id, first_name, last_name, item_id, item_name, quantity, payment_amount)
    VALUES (%(uniq_id)s, %(date_time)s, %(city_id)s, %(city_name)s, %(customer_id)s, %(first_name)s, %(last_name)s, %(item_id)s, %(item_name)s, %(quantity)s, %(payment_amount)s);"""
    
    with psycopg.connect(**PG_CONNECTION) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserOrderModel(**row)
                cur.execute(query, respmodel.model_dump())
            conn.commit()  # ✅ Сохраняем изменения
            print('user_order_log committed')


def insert_user_activity_log(**kwargs):
    ds = kwargs['ds']
    payload = {'limit': '20000000', 'filter': {'date': ds}}
    resp = requests.post(urljoin(API_host, 'user_activity_log'), data=json.dumps(payload))
    resp.raise_for_status()
    data = resp.json()
    
    query = f"""INSERT INTO public.user_activity_log(uniq_id, date_time, action_id, customer_id, quantity)
    VALUES (%(uniq_id)s, %(date_time)s, %(action_id)s, %(customer_id)s, %(quantity)s);"""
    
    with psycopg.connect(**PG_CONNECTION) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserActivityModel(**row)
                cur.execute(query, respmodel.model_dump())
            conn.commit()  # ✅ Сохраняем изменения
            print('user_activity_log committed')


def load_d_customer(**kwargs):  # ✅ Добавлен **kwargs
    ds = kwargs['ds']           # ✅ Получаем дату из контекста Airflow
    query = f"""
    WITH api_data AS (
        SELECT DISTINCT ON (uol.customer_id)
            uol.customer_id, uol.first_name, uol.last_name
        FROM public.user_order_log uol
        WHERE uol.date_time::date = '{ds}'::date
        ORDER BY uol.customer_id, uol.date_time DESC
    )
    INSERT INTO public.d_customer_stg (id, customer_id, first_name, last_name)
    SELECT dim.id, uol.customer_id, uol.first_name, uol.last_name
    FROM api_data uol
    LEFT JOIN public.d_customer dim 
           ON dim.customer_id = uol.customer_id
          AND '{ds}'::date BETWEEN dim.start_date AND dim.end_date
    WHERE (uol.first_name != dim.first_name OR uol.last_name != dim.last_name)
       OR dim.customer_id IS NULL;

    BEGIN;
    UPDATE public.d_customer
    SET end_date = '{ds}'::date - interval '1 day'
    WHERE id IN (SELECT id FROM public.d_customer_stg WHERE id IS NOT NULL);

    INSERT INTO public.d_customer(customer_id, first_name, last_name, start_date, end_date)
    SELECT stg.customer_id, stg.first_name, stg.last_name, '{ds}'::date, '9999-12-31'::date
    FROM public.d_customer_stg stg;

    INSERT INTO public.d_customer(customer_id, first_name, last_name, start_date, end_date)
    SELECT DISTINCT uol.customer_id, 'неизвестно', 'неизвестно', '{ds}'::date, '9999-12-31'::date
    FROM public.user_activity_log uol
    LEFT JOIN public.d_customer dim USING (customer_id)
    WHERE dim.id IS NULL;
    COMMIT;
    """
    with psycopg.connect(**PG_CONNECTION) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            conn.commit()  # ✅ КРИТИЧЕСКИ ВАЖНО: сохраняем транзакцию


def load_d_city(**kwargs):  # ✅ Добавлен **kwargs
    ds = kwargs['ds']       # ✅ Получаем дату
    query = f"""
    WITH api_data AS (
        SELECT DISTINCT ON (uol.city_id)
            uol.city_id, uol.city_name
        FROM public.user_order_log uol
        WHERE uol.date_time::date = '{ds}'::date
        ORDER BY uol.city_id, uol.date_time DESC
    )
    INSERT INTO public.d_city_stg (id, city_id, city_name)
    SELECT dim.id, uol.city_id, uol.city_name
    FROM api_data uol
    LEFT JOIN public.d_city dim 
           ON dim.city_id = uol.city_id
          AND '{ds}'::date BETWEEN dim.start_date AND dim.end_date
    WHERE (uol.city_name != dim.city_name)
       OR dim.city_id IS NULL;

    BEGIN;
    UPDATE public.d_city
    SET end_date = '{ds}'::date - interval '1 day'
    WHERE id IN (SELECT id FROM public.d_city_stg WHERE id IS NOT NULL);

    INSERT INTO public.d_city(city_id, city_name, start_date, end_date)
    SELECT stg.city_id, stg.city_name, '{ds}'::date, '9999-12-31'::date
    FROM public.d_city_stg stg;
    COMMIT;
    """
    with psycopg.connect(**PG_CONNECTION) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            conn.commit()  # ✅ Сохраняем транзакцию


def load_d_item(**kwargs):  # ✅ Добавлен **kwargs
    ds = kwargs['ds']       # ✅ Получаем дату
    query = f"""
    WITH api_data AS (
        SELECT DISTINCT ON (uol.item_id)
            uol.item_id, uol.item_name
        FROM public.user_order_log uol
        WHERE uol.date_time::date = '{ds}'::date
        ORDER BY uol.item_id, uol.date_time DESC
    )
    INSERT INTO public.d_item_stg (id, item_id, item_name)
    SELECT dim.id, uol.item_id, uol.item_name
    FROM api_data uol
    LEFT JOIN public.d_item dim 
           ON dim.item_id = uol.item_id
          AND '{ds}'::date BETWEEN dim.start_date AND dim.end_date
    WHERE (uol.item_name != dim.item_name)
       OR dim.item_id IS NULL;

    BEGIN;
    UPDATE public.d_item
    SET end_date = '{ds}'::date - interval '1 day'
    WHERE id IN (SELECT id FROM public.d_item_stg WHERE id IS NOT NULL);

    INSERT INTO public.d_item(item_id, item_name, start_date, end_date)
    SELECT stg.item_id, stg.item_name, '{ds}'::date, '9999-12-31'::date
    FROM public.d_item_stg stg;
    COMMIT;
    """
    with psycopg.connect(**PG_CONNECTION) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            conn.commit()  # ✅ Сохраняем транзакцию


def load_f_order(**kwargs):  # ✅ Добавлен **kwargs
    ds = kwargs['ds']        # ✅ Получаем дату
    query = f"""
    INSERT INTO public.f_order (order_id, create_date, customer_id, city_id, item_id, quantity, payment_amount)
    SELECT DISTINCT ON (uol.uniq_id)
           uol.uniq_id         AS order_id,
           uol.date_time::date AS create_date,
           cus.id              AS customer_id,
           c.id                AS city_id,
           it.id               AS item_id,
           uol.quantity,
           uol.payment_amount
    FROM public.user_order_log uol
    JOIN public.d_city c
      ON c.city_id = uol.city_id
     AND '{ds}'::date BETWEEN c.start_date AND c.end_date
    JOIN public.d_customer cus
      ON cus.customer_id = uol.customer_id
     AND '{ds}'::date BETWEEN cus.start_date AND cus.end_date
    JOIN public.d_item it
      ON it.item_id = uol.item_id
     AND '{ds}'::date BETWEEN it.start_date AND it.end_date
    WHERE uol.date_time::date = '{ds}'::date
    ORDER BY uol.uniq_id, uol.date_time DESC;
    """
    with psycopg.connect(**PG_CONNECTION) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            conn.commit()  

def load_f_order():
    query = """
INSERT INTO public.f_order (order_id, create_date, customer_id, city_id, item_id, quantity, payment_amount)
SELECT  DISTINCT ON (uniq_id)
       uniq_id         AS order_id,
       date_time::date AS create_date,
       cus.id      AS customer_id,
       c.id         AS city_id,
       it.id        AS item_id,
       quantity,
       payment_amount
FROM public.user_order_log uol
         JOIN public.d_city c on c.city_id = uol.city_id  and '{{ds}}' BETWEEN c.start_date AND c.end_date
         JOIN public.d_customer cus ON cus.customer_id = uol.customer_id and '{{ds}}' BETWEEN cus.start_date AND cus.end_date
         JOIN public.d_item it on it.item_id = uol.item_id  and '{{ds}}' BETWEEN it.start_date AND it.end_date
WHERE uol.date_time::date = '{{ds}}'
            ORDER BY uniq_id, date_time DESC;
    """
    with psycopg.connect(
            **PG_CONNECTION
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            conn.commit()  

def load_f_activity():
    query = """
INSERT INTO public.f_activity (activity_id, create_date, customer_id, action_id, quantity)
SELECT DISTINCT ON (uniq_id)
       uniq_id         AS activity_id,
       date_time::date AS create_date,
       cus.id      AS customer_id,
       ual.action_id      ,
       quantity
FROM public.user_activity_log ual
         JOIN public.d_customer cus ON cus.customer_id = ual.customer_id and '{{ ds }}' BETWEEN cus.start_date AND cus.end_date
         WHERE ual.date_time::date = '{{ ds }}'
            ORDER BY uniq_id, date_time DESC 
    """
    with psycopg.connect(
            **PG_CONNECTION
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            conn.commit()  

def load_report():
    query = """
INSERT INTO customer_report(customer_id ,first_name, last_name, uniq_actions, different_actions,
                            days_with_actions,
                            total_actions, uniq_orders, days_with_orders,
                            cities_visited, different_items_bought, money_spent)
    WITH
         agg_actions AS (SELECT customer_id,
                       COUNT(DISTINCT ual.activity_id)      AS uniq_actions,
                       COUNT(DISTINCT action_id)        AS different_actions,
                       COUNT(DISTINCT ual.create_date)    AS days_with_actions,
                       SUM(ual.quantity)                AS total_actions
                       FROM f_activity ual
                       GROUP BY customer_id ),
         agg_orders AS (SELECT customer_id,
                   COUNT(DISTINCT uol.order_id)      AS uniq_orders,
                   COUNT(DISTINCT uol.create_date)    AS days_with_orders,
                   COUNT(DISTINCT city_id)          AS cities_visited,
                   COUNT(DISTINCT item_id)          AS different_items_bought,
                   SUM(payment_amount)              AS money_spent
                   FROM f_order uol
                   GROUP BY customer_id )
    SELECT dc.id ,
           dc.first_name ,
           dc.last_name ,
           uniq_actions,
           different_actions,
           days_with_actions,
           total_actions,
           uniq_orders,
           days_with_orders,
           cities_visited,
           different_items_bought,
           money_spent
    FROM agg_actions ual
             FULL JOIN
         agg_orders uol USING (customer_id)
    JOIN d_customer dc on dc.id = coalesce(uol.customer_id, ual.customer_id)
     ON CONFLICT (customer_id) DO UPDATE
     SET 
     uniq_actions = EXCLUDED.uniq_actions,
     different_actions = EXCLUDED.different_actions,
     total_actions = EXCLUDED.total_actions,
     uniq_orders = EXCLUDED.uniq_orders,
     days_with_orders = EXCLUDED.days_with_orders,
     cities_visited = EXCLUDED.cities_visited,
     different_items_bought = EXCLUDED.different_items_bought,
     money_spent = EXCLUDED.money_spent; 
    """
    with psycopg.connect(
            **PG_CONNECTION
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(query)
            conn.commit()



with DAG('api_data_load',
         default_args=default_args,
         start_date=datetime(2024, 1, 1),
         schedule_interval='@daily',
         catchup=True,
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
    
    d_customer = PythonOperator(
        task_id='d_customer',
        python_callable=load_d_customer,
        provide_context=True
    )
    
    d_city = PythonOperator(
        task_id='d_city',
        python_callable=load_d_city,
        provide_context=True
    )

    d_item = PythonOperator(
        task_id='d_item',
        python_callable=load_d_item,
        provide_context=True
    )

    f_order = PythonOperator(
        task_id='f_order',
        python_callable=load_f_order,
        provide_context=True
    )

    f_activity = PythonOperator(task_id='f_activity',
                                python_callable=load_f_activity,
                                provide_context=True
                                )

    customer_report =  PythonOperator(task_id='customer_report',
                                      python_callable=load_report,
                                      provide_context=True
                                      )
    
    order_log >> activity_log >> d_customer >> d_city >> d_item >> f_order >> f_activity >> customer_report