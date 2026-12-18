import uuid

import psycopg
from repository.shop_api_postgres_repository import ShopAPIPostgresRepository


class ShopAPITestPostgresRepository(ShopAPIPostgresRepository):
    """Тестовый репозиторий для работы с тестовой БД."""
    
    def __init__(self):
        # Переписываем параметры подключения для тестовой БД
        self.conn_info = {
            'user': 'airflow',
            'password': 'airflow',
            'dbname': 'airflow',
            'host': 'localhost',
            'port': 5432,
            'autocommit': True
        }

    def create_test_db(self):
        """Создаёт уникальную тестовую БД и переключает подключение на неё."""
        with psycopg.connect(**self.conn_info) as conn:
            dbid = uuid.uuid1()
            self.dbid = "aftest_" + str(dbid).replace("-", "_")
            conn.execute("CREATE DATABASE " + str(self.dbid))
            print("dbid is", dbid)
            # Переключаем подключение на новую тестовую БД
            self.conn_info["dbname"] = self.dbid