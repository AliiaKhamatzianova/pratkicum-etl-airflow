WITH
     api_data AS (
         SELECT DISTINCT ON (uol.customer_id)
             uol.customer_id,
             uol.first_name,
             uol.last_name
         FROM public.user_order_log uol
         WHERE uol.date_time::date = '{{ ds }}'::date
         ORDER BY uol.customer_id, uol.date_time DESC
)
INSERT INTO public.d_customer_stg (id, customer_id, first_name, last_name)
SELECT dim.id,
       uol.customer_id,
       uol.first_name,
       uol.last_name
FROM api_data uol
LEFT JOIN public.d_customer dim 
       ON dim.customer_id = uol.customer_id
      AND '{{ ds }}'::date BETWEEN dim.start_date AND dim.end_date
WHERE ((uol.first_name != dim.first_name
    OR uol.last_name != dim.last_name) AND dim.end_date='9999-12-31'::date)
   OR dim.customer_id IS NULL;