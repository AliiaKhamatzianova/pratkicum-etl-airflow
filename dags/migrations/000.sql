CREATE SCHEMA raw;
CREATE SCHEMA stg;
CREATE SCHEMA ods;
CREATE SCHEMA cdm;
CREATE SCHEMA rep;

CREATE TABLE raw.user_order_log (
    id bigint,
    uniq_id varchar ,
    date_time timestamp ,
    city_id bigint ,
    city_name varchar ,
    customer_id bigint ,
    first_name varchar ,
    last_name varchar,
    item_id bigint ,
    item_name varchar,
    quantity bigint ,
    payment_amount numeric(14, 2) ,
    CONSTRAINT user_order_log_pkey PRIMARY KEY (id)
);

CREATE TABLE raw.user_activity_log (
    id bigint,
    uniq_id varchar ,
    date_time timestamp ,
    action_id bigint,
    customer_id bigint ,
    quantity bigint ,
    CONSTRAINT user_activity_log_pkey PRIMARY KEY (id)
);

CREATE TABLE ods.user_order_log (
    id bigint GENERATED ALWAYS AS IDENTITY NOT NULL,
    uniq_id varchar ,
    date_time timestamp ,
    city_id bigint ,
    city_name varchar ,
    customer_id bigint ,
    first_name varchar ,
    last_name varchar,
    item_id bigint ,
    item_name varchar,
    quantity bigint ,
    payment_amount numeric(14, 2) ,
    CONSTRAINT user_order_log_pkey PRIMARY KEY (id)
);

CREATE TABLE ods.user_activity_log (
    id bigint GENERATED ALWAYS AS IDENTITY NOT NULL,
    uniq_id varchar ,
    date_time timestamp ,
    action_id bigint,
    customer_id bigint ,
    quantity bigint ,
    CONSTRAINT user_activity_log_pkey PRIMARY KEY (id)
);