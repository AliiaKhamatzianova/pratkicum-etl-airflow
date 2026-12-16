INSERT INTO ods.user_activity_log(ID, uniq_id, date_time, action_id, customer_id, quantity)
SELECT max(id),
       uniq_id,
       max(date_time),
       max(action_id),
       max(customer_id),
       max(quantity)
FROM raw.user_activity_log
WHERE date_time::date = '{{ ds }}'::date
GROUP BY uniq_id