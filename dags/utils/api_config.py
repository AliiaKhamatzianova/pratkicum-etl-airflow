import json

import psycopg
from data_models.user_activity_log_model import UserActivityModel
from data_models.user_order_log_model import UserOrderModel
from repository.shop_api_postgres_repository import pg_connect
from repository.shop_api_psycopg_repository import ShopAPIPostgresRepository 


def get_insert_user_order_log(**kwargs):
    if repo is None:
        repo = ShopAPIPostgresRepository()
    raw_data = get_order_log(**kwargs)
    data = json.loads(raw_data)
    order_logs = [UserOrderModel(**row) for row in data]
    repo.save_order_logs(order_logs) 
    query = """INSERT INTO public.user_order_log(ID, uniq_id, date_time, city_id, city_name, customer_id, first_name, last_name, item_id, item_name, quantity, payment_amount)
    VALUES (%(id)s, %(uniq_id)s, %(date_time)s, %(city_id)s, %(city_name)s, %(customer_id)s, %(first_name)s, %(last_name)s, %(item_id)s, %(item_name)s, %(quantity)s, %(payment_amount)s);"""
    
    with psycopg.connect(**pg_connect()) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserOrderModel(**row)
                print(respmodel.model_dump())
                cur.execute(query, respmodel.model_dump())
            conn.commit()


def get_insert_user_activity_log(**kwargs):
    if repo is None:
        repo = ShopAPIPostgresRepository()
    raw_data = get_activity_log(**kwargs)
    data = json.loads(raw_data)
    activity_logs = [UserActivityModel(**row) for row in data]
    repo.save_activity_logs(activity_logs)
    query = """INSERT INTO public.user_activity_log(ID, uniq_id, date_time, action_id, customer_id, quantity)
    VALUES (%(id)s, %(uniq_id)s, %(date_time)s, %(action_id)s, %(customer_id)s, %(quantity)s);"""
    
    with psycopg.connect(**pg_connect()) as conn:
        with conn.cursor() as cur:
            for row in data:
                respmodel = UserActivityModel(**row)
                print(respmodel.model_dump())
                cur.execute(query, respmodel.model_dump())
            conn.commit()