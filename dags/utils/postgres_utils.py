import psycopg

PG_CONNECTION = {
    'dbname': 'playground_etl_20261210_d56f8ff038',
    'user': 'de_etl_20261210_d56f8ff038',
    'host': 'rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net',
    'password': '462521cc727b438c9c5b02272eaea2e8',
    'port': 6432
}

def execute_postgres_query(**kwargs):
    query = kwargs['query']
    params = kwargs['params']
    with psycopg.connect(
            **PG_CONNECTION
    ) as conn:
        with conn.cursor() as cur:
            cur.execute(query, params)