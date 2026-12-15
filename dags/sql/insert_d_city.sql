BEGIN TRANSACTION;

UPDATE public.d_city
SET end_date = '{{ ds }}'::date - interval '1 day'
WHERE id IN (SELECT id
             FROM public.d_city_stg
             WHERE id IS NOT NULL);

INSERT INTO public.d_city(city_id, city_name, start_date, end_date)
SELECT stg.city_id,
       stg.city_name,
       '{{ ds }}'::date,
       '9999-12-31'::date
FROM public.d_city_stg stg;

COMMIT TRANSACTION;