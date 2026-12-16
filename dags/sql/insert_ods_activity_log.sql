INSERT INTO ods.user_activity_log(ID, action_id, date_time, customer_id, quantity)
SELECT max(id),
       max(action_id),
       max(date_time),
       customer_id,
       max(quantity)
FROM raw.user_activity_log uol
WHERE date_time = '{{ ds }}'
GROUP BY customer_id
