CREATE TABLE IF NOT EXISTS raw.customer_research(
        date_id     TIMESTAMP NOT NULL,
        category_id BIGINT,
        geo_id      BIGINT,
        sales_qty   BIGINT,
        sales_amt   BIGINT
);

-- Комментарии к таблице
COMMENT ON TABLE raw.customer_research IS 'Данные о покупках на конкурирующем сайте';

-- Комментарии к полям
COMMENT ON COLUMN raw.customer_research.date_id IS 'Дата отчёта';
COMMENT ON COLUMN raw.customer_research.category_id IS 'Категория товара';
COMMENT ON COLUMN raw.customer_research.geo_id IS 'Идентификатор локации (идентификаторы совпадают с d_city)';
COMMENT ON COLUMN raw.customer_research.sales_qty IS 'Количество проданных товаров';
COMMENT ON COLUMN raw.customer_research.sales_amt IS 'Суммарная стоимость проданных товаров в данной категории'