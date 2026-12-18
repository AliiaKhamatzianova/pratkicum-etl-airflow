import pytest

from db_migrator import run_migration
from tests.fakes.ShopApiTestRepository import ShopAPITestPostgresRepository


# Фикстура для подготовки тестового репозитория (из задания)
@pytest.fixture(scope='class')
def test_repo():
    """Создаёт тестовую БД, выполняет миграции и возвращает репозиторий."""
    repo = ShopAPITestPostgresRepository()  # создаём репозиторий
    repo.create_test_db()                   # создаём тестовую БД
    run_migration(repo=repo)                # выполняем миграции
    yield repo                              # возвращаем репозиторий в тест
    # Код после yield выполняется ПОСЛЕ завершения всех тестов класса:
    repo.conn_info['dbname'] = 'airflow'    # возвращаем airflow в conn_info
    # Удаляем тестовую БД:
    repo.execute_postgres_query(query=f'DROP DATABASE {repo.dbid};', params=[])


# Задание 1: фикстура с датой теста
@pytest.fixture(scope='class')
def test_date():
    """Возвращает дату для тестов."""
    return '2024-09-01'