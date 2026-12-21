Проект по построению полноценного ETL-пайплайна для сбора, очистки и агрегации данных о продажах собственного магазина и данных конкурентов с целью расчёта доли рынка.

## 🏗 Архитектура и поток данных

Данные проходят через следующие слои хранилища (DWH):
1. **RAW**: Сырые данные из API (`user_order_log`, `user_activity_log`, `customer_research`).
2. **ODS**: Очищенные и дедуплицированные данные (Operational Data Store).
3. **STG**: Промежуточный слой для выявления изменений (SCD Type 2).
4. **CDM**: Core Data Model (Схема "Звезда"): измерения (`d_city`, `d_customer`, `d_item`) и факты (`f_order`, `f_activity`, `f_customer_research`).
5. **REP**: Витрина данных (`market_share_report`) для бизнес-аналитики.

graph LR
    API[Shop API] -->|HTTP| RAW[(RAW Layer)]
    RAW -->|Deduplication| ODS[(ODS Layer)]
    ODS -->|SCD Type 2| STG[(STG Layer)]
    STG -->|Transform| CDM[(CDM Layer)]
    CDM -->|Aggregation| REP[(REP Layer)]
    
    subgraph Airflow
    DAG1[api_data_load] --> DAG2[datamarts_load]
    DAG2 -->|Dataset Trigger| DAG3[load_market_share]
    end

🛠 Технологический стек

    Orchestration: Apache Airflow 2.10.3
    Database: PostgreSQL 14+ (psycopg 3)
    Data Validation: Pydantic
    Testing: pytest 8.3.4, pytest-mock 3.14.0
    Templating: Jinja2

📁 Структура проекта

dags/

├── api_data_load.py            # Извлечение данных из API в RAW

├── datamarts_load.py           # Трансформация RAW -> ODS -> CDM

├── load_market_share.py        # Сборка итоговой витрины (Dataset-driven)

├── db_migrator.py              # Управление миграциями схемы БД

├── data_models/                # Pydantic-модели для валидации данных

├── repository/                 # Паттерн Repository (Postgres, Fake, Test)

├── utils/                      # Утилиты для работы с API и БД

├── datasets/                   # Конфигурация Airflow Datasets

├── sql/                        # SQL-скрипты трансформаций

└── tests/                      # Unit и Integration тесты
    
    ├── fakes/                  # Имитаторы репозиториев
    
    ├── test_data/              # SQL-фикстуры для тестов
    
    ├── conftest.py             # Глобальные фикстуры pytest
    
    └── test_*.py               # Сценарии тестирования

🚀 Запуск и настройка

1. Локальное окружение для тестов
cd ~/data_eng/pratkicum-etl-airflow
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt  # apache-airflow==2.10.3, pytest==8.3.4, pytest-mock==3.14.0, psycopg, pydantic
export PYTHONPATH=$PYTHONPATH:$(pwd)/dags

2. Запуск тестов
# Тестирование Python-логики парсинга
pytest dags/tests/test_customer_research.py -v

# Тестирование SQL-скриптов трансформации (требует запущенного PostgreSQL)
pytest dags/tests/test_postgres_scripts.py -v

3. Запуск пайплайна в Airflow

    Убедитесь, что Docker-контейнеры Airflow запущены.
    Включите DAG db_migrator для применения миграций (создание схем и таблиц).
    Включите DAG api_data_load и datamarts_load.
    Для финальной проверки запустите Backfill за период: 2024-06-01 по 2024-12-01.

📈 Итоговая витрина: rep.market_share_report
Рассчитывает долю магазина по формуле: X / (X + Y), где:

    X — суммарные продажи нашего магазина (cdm.f_order)
    Y — суммарные продажи конкурентов (cdm.f_customer_research)

Поля витрины:

    date_time: Дата отчёта
    city_id: ID локации
    qty_share: Доля по количеству товаров (FLOAT)
    amt_share: Доля по выручке (FLOAT)

Загрузка витрины идемпотентна благодаря использованию ON CONFLICT (date_time, city_id) DO UPDATE.
