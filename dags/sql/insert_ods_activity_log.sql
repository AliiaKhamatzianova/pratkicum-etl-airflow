INSERT INTO ods.user_activity_log(ID, action_id, date_time, customer_id, quantity)
SELECT DISTINCT ON (id)
       id,
       action_id,
       date_time,
       customer_id,
       quantity
FROM raw.user_activity_log
WHERE date_time::date = '{{ ds }}'::date
ORDER BY id, date_time DESC