from airflow.datasets import Dataset

order_log_dataset = Dataset("postgres://raw/user_order_log")
activity_log_dataset = Dataset("postgres://raw/user_activity_log")
customer_dataset = Dataset("postgres://cdm/customer_report")