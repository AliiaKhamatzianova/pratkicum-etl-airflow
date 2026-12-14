import json
from datetime import datetime
from urllib.parse import urljoin

import pydantic
import requests

API_host = 'https://de-start-sprint-etl-airflow-api.de.education-services.ru'

PG_CONNECTION = {
    'dbname': 'playground_etl_20261210_d56f8ff038',
    'user': 'de_etl_20261210_d56f8ff038',
    'host': 'rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net',
    'password': '462521cc727b438c9c5b02272eaea2e8',
    'port': 6432
}


class UserActivityModel(pydantic.BaseModel):
    id: int
    uniq_id: str
    date_time: datetime
    city_id: int
    city_name: str
    customer_id: int
    first_name: str
    last_name: str
    item_id: int
    item_name: str
    quantity: int
    payment_amount: int
