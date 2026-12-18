from datetime import datetime

from fakes.ShopApiRepositoryFake import ShopAPIRepositoryFake
from utils.api_config import get_insert_user_order_log


class TestOrderLog:
    def test_insert_order_log(self, mocker):
        # Подменяем функцию get_order_log, чтобы она возвращала тестовые данные
        mock_get = mocker.patch('utils.api_config.get_order_log')
        mock_get.return_value = """[
                        {"id":1,
                        "uniq_id":"6086052ae29453fa02991041fdcb4ec3",
                        "date_time":"2024-08-29T00:00:00",
                        "city_id":2,
                        "city_name":"Ярославль",
                        "customer_id":2518,
                        "first_name":"Ольга",
                        "last_name":"Лебедева",
                        "item_id":0,
                        "item_name":"Молоко 1%",
                        "quantity":2,
                        "payment_amount":200
                        },
                        {"id":2,
                        "uniq_id":"cb23b5aad3836cf767eb8de21252d7dd",
                        "date_time":"2024-08-29T00:00:00",
                        "city_id":1,
                        "city_name":"Ростов",
                        "customer_id":4214,
                        "first_name":"Екатерина",
                        "last_name":"Морозова",
                        "item_id":1,
                        "item_name":"Молоко 3%",
                        "quantity":3,
                        "payment_amount":360}]"""
        
        # Создаём фейковый репозиторий
        repo = ShopAPIRepositoryFake()
        
        # Вызываем тестируемую функцию с фейковым репозиторием
        get_insert_user_order_log(repo=repo)

        # Проверяем, что в репозиторий попали 2 записи
        assert len(repo.order_logs) == 2

        # Проверяем первую запись
        first_log = repo.order_logs[0]
        assert first_log.id == 1
        assert first_log.uniq_id == "6086052ae29453fa02991041fdcb4ec3"
        assert first_log.date_time == datetime(2024, 8, 29, 0, 0)
        assert first_log.city_id == 2
        assert first_log.city_name == "Ярославль"
        assert first_log.customer_id == 2518
        assert first_log.first_name == "Ольга"
        assert first_log.last_name == "Лебедева"
        assert first_log.item_id == 0
        assert first_log.item_name == "Молоко 1%"
        assert first_log.quantity == 2
        assert first_log.payment_amount == 200

        # Проверяем вторую запись
        second_log = repo.order_logs[1]
        assert second_log.id == 2
        assert second_log.uniq_id == "cb23b5aad3836cf767eb8de21252d7dd"
        assert second_log.date_time == datetime(2024, 8, 29, 0, 0)
        assert second_log.city_id == 1
        assert second_log.city_name == "Ростов"
        assert second_log.customer_id == 4214
        assert second_log.first_name == "Екатерина"
        assert second_log.last_name == "Морозова"
        assert second_log.item_id == 1
        assert second_log.item_name == "Молоко 3%"
        assert second_log.quantity == 3
        assert second_log.payment_amount == 360