CREATE TABLE IF NOT EXISTS ods.customer_research(
        id           BIGINT GENERATED ALWAYS AS IDENTITY,
        date_id      TIMESTAMP NOT NULL,
        category_id  BIGINT,
        geo_id       BIGINT,
        sales_qty    BIGINT,
        sales_amt    BIGINT,
        CONSTRAINT customer_research_unique_key UNIQUE (date_id, category_id, geo_id),
        CONSTRAINT customer_research_pk PRIMARY KEY (id)
);

-- Комментарий к таблице
COMMENT ON TABLE ods.customer_research IS 'Данные о покупках на конкурирующем сайте (очищенный слой ODS)';

-- Комментарии к полям
COMMENT ON COLUMN ods.customer_research.id IS 'Суррогатный первичный ключ (автоинкремент)';
COMMENT ON COLUMN ods.customer_research.date_id IS 'Дата отчёта';
COMMENT ON COLUMN ods.customer_research.category_id IS 'Категория товара';
COMMENT ON COLUMN ods.customer_research.geo_id IS 'Идентификатор локации (идентификаторы совпадают с d_city)';
COMMENT ON COLUMN ods.customer_research.sales_qty IS 'Количество проданных товаров';
COMMENT ON COLUMN ods.customer_research.sales_amt IS 'Суммарная стоимость проданных товаров в данной категории';

-- Комментарии к ограничениям
COMMENT ON CONSTRAINT customer_research_unique_key ON ods.customer_research IS 'Уникальность записи по дате, категории и локации';
COMMENT ON CONSTRAINT customer_research_pk ON ods.customer_research IS 'Первичный ключ таблицы';