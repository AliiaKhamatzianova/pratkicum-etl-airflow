import json

import requests
from data_models.user_order_log_model import UserOrderModel
from data_models.user_activity_log_model import UserActivityModel
from repository.shop_api_postgres_repository import ShopAPIPostgresRepository


# ✅ НОВАЯ ФУНКЦИЯ — её будем подменять через mocker.patch
def get_order_log(date: str, limit: int = 20000000) -> str:
    """Получает данные о заказах из API. Возвращает JSON-строку."""
    url = "http://shop-api:5000/user_order_log"
    response = requests.post(
        url,
        json={'limit': str(limit), 'filter': {'date': date}},
        headers={'Content-Type': 'application/json'}
    )
    return response.text


# ✅ НОВАЯ ФУНКЦИЯ — для теста активностей
def get_activity_log(date: str, limit: int = 20000000) -> str:
    """Получает данные об активностях из API. Возвращает JSON-строку."""
    url = "http://shop-api:5000/user_activity_log"
    response = requests.post(
        url,
        json={'limit': str(limit), 'filter': {'date': date}},
        headers={'Content-Type': 'application/json'}
    )
    return response.text


def get_insert_user_order_log(repo: ShopAPIPostgresRepository = None, **kwargs):
    """Загружает данные о заказах из API и сохраняет в репозиторий."""
    if repo is None:
        repo = ShopAPIPostgresRepository()
    
    # Получаем дату из контекста Airflow
    if 'ds' in kwargs:
        date = kwargs['ds']
    else:
        from datetime import datetime
        date = datetime.now().strftime('%Y-%m-%d')
    
    # ✅ ВАЖНО: вызываем именно get_order_log, чтобы mocker.patch работал
    data = get_order_log(date=date)
    data = json.loads(data)
    
    # Преобразуем в модели и сохраняем
    order_logs = [UserOrderModel(**row) for row in data]
    repo.save_order_logs(order_logs)


def get_insert_user_activity_log(repo: ShopAPIPostgresRepository = None, **kwargs):
    """Загружает данные об активностях из API и сохраняет в репозиторий."""
    if repo is None:
        repo = ShopAPIPostgresRepository()
    
    if 'ds' in kwargs:
        date = kwargs['ds']
    else:
        from datetime import datetime
        date = datetime.now().strftime('%Y-%m-%d')
    
    # ✅ ВАЖНО: вызываем именно get_activity_log
    data = get_activity_log(date=date)
    data = json.loads(data)
    
    activity_logs = [UserActivityModel(**row) for row in data]
    repo.save_activity_logs(activity_logs)