CREATE TABLE IF NOT EXISTS cdm.f_customer_research(
        id           BIGINT GENERATED ALWAYS AS IDENTITY NOT NULL,
        date_id      TIMESTAMP NOT NULL,
        category_id  BIGINT,
        city_id      BIGINT,
        sales_qty    BIGINT,
        sales_amt    BIGINT,
        CONSTRAINT f_research_pkey PRIMARY KEY (id),
        CONSTRAINT fk_city FOREIGN KEY (city_id) REFERENCES cdm.d_city (id)
);

-- Комментарий к таблице
COMMENT ON TABLE cdm.f_customer_research IS 'Таблица факта с данными о покупках на конкурирующем сайте (слой CDM)';

-- Комментарии к полям
COMMENT ON COLUMN cdm.f_customer_research.id IS 'Суррогатный первичный ключ (автоинкремент)';
COMMENT ON COLUMN cdm.f_customer_research.date_id IS 'Дата отчёта';
COMMENT ON COLUMN cdm.f_customer_research.category_id IS 'Категория товара';
COMMENT ON COLUMN cdm.f_customer_research.city_id IS 'Идентификатор города (ссылка на cdm.d_city.id). Значения берутся из ods.customer_research.geo_id через связку с d_city.city_id';
COMMENT ON COLUMN cdm.f_customer_research.sales_qty IS 'Количество проданных товаров';
COMMENT ON COLUMN cdm.f_customer_research.sales_amt IS 'Суммарная стоимость проданных товаров в данной категории';

-- Комментарии к ограничениям
COMMENT ON CONSTRAINT f_research_pkey ON cdm.f_customer_research IS 'Первичный ключ таблицы';
COMMENT ON CONSTRAINT fk_city ON cdm.f_customer_research IS 'Внешний ключ на таблицу измерений городов (cdm.d_city)';