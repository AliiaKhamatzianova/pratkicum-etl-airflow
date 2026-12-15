WITH
     api_data AS (
         SELECT DISTINCT ON (uol.city_id)
             uol.city_id,
             uol.city_name
         FROM public.user_order_log uol
         WHERE uol.date_time::date = '{{ ds }}'::date
         ORDER BY uol.city_id, uol.date_time DESC
)
INSERT INTO public.d_city_stg (id, city_id, city_name)
SELECT dim.id,
       uol.city_id,
       uol.city_name
FROM api_data uol
LEFT JOIN public.d_city dim 
       ON dim.city_id = uol.city_id
      AND '{{ ds }}'::date BETWEEN dim.start_date AND dim.end_date
WHERE (uol.city_name != dim.city_name AND dim.end_date='9999-12-31'::date)
   OR dim.city_id IS NULL;