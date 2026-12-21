CREATE TABLE IF NOT EXISTS rep.market_share_report (
        date_time   TIMESTAMP NOT NULL,
        city_id     BIGINT NOT NULL,
        qty_share   FLOAT ,
        amt_share   FLOAT,
        CONSTRAINT market_share_report_uniq UNIQUE(date_time, city_id)
);

-- Комментарий к таблице
COMMENT ON TABLE rep.market_share_report IS 'Витрина отчёта по доле рынка: сравнение количества проданного товара и выручки с конкурентами в разрезе даты и города';

-- Комментарии к полям
COMMENT ON COLUMN rep.market_share_report.date_time IS 'Дата и время отчёта';
COMMENT ON COLUMN rep.market_share_report.city_id IS 'ID локации (города)';
COMMENT ON COLUMN rep.market_share_report.qty_share IS 'Доля по количеству товара (отношение продаж к конкурентам)';
COMMENT ON COLUMN rep.market_share_report.amt_share IS 'Доля по выручке (отношение продаж к конкурентам)';

-- Комментарий к ограничению
COMMENT ON CONSTRAINT market_share_report_uniq ON rep.market_share_report IS 'Уникальность записи по дате отчёта и ID локации';