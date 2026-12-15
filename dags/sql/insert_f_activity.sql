INSERT INTO public.f_activity (activity_id, create_date, customer_id, action_id, quantity)
SELECT DISTINCT ON (ual.uniq_id)
       ual.uniq_id         AS activity_id,
       ual.date_time::date AS create_date,
       cus.id              AS customer_id,
       ual.action_id,
       ual.quantity
FROM public.user_activity_log ual
JOIN public.d_customer cus 
  ON cus.customer_id = ual.customer_id 
 AND '{{ ds }}'::date BETWEEN cus.start_date AND cus.end_date
WHERE ual.date_time::date = '{{ ds }}'::date
ORDER BY ual.uniq_id, ual.date_time DESC
ON CONFLICT (activity_id) DO NOTHING;