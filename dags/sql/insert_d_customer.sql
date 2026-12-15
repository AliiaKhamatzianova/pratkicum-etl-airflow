BEGIN TRANSACTION;

UPDATE public.d_customer 
SET end_date = '{{ ds }}'::date - interval '1 day'
WHERE id IN (SELECT id
             FROM public.d_customer_stg
             WHERE id IS NOT NULL);

INSERT INTO public.d_customer(customer_id, first_name, last_name, start_date, end_date)
SELECT stg.customer_id,
       stg.first_name,
       stg.last_name,
       '{{ ds }}'::date,
       '9999-12-31'::date
FROM public.d_customer_stg stg;

COMMIT TRANSACTION;