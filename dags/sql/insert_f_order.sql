INSERT INTO public.f_order (order_id, create_date, customer_id, city_id, item_id, quantity, payment_amount)
SELECT DISTINCT ON (uol.uniq_id)
       uol.uniq_id         AS order_id,
       uol.date_time::date AS create_date,
       cus.id              AS customer_id,
       c.id                AS city_id,
       it.id               AS item_id,
       uol.quantity,
       uol.payment_amount
FROM public.user_order_log uol
JOIN public.d_city c 
  ON c.city_id = uol.city_id 
 AND '{{ ds }}'::date BETWEEN c.start_date AND c.end_date
JOIN public.d_customer cus 
  ON cus.customer_id = uol.customer_id 
 AND '{{ ds }}'::date BETWEEN cus.start_date AND cus.end_date
JOIN public.d_item it 
  ON it.item_id = uol.item_id 
 AND '{{ ds }}'::date BETWEEN it.start_date AND it.end_date
WHERE uol.date_time::date = '{{ ds }}'::date
ORDER BY uol.uniq_id, uol.date_time DESC
ON CONFLICT (order_id) DO NOTHING;