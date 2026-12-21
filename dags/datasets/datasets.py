from airflow.datasets import Dataset

order_log_dataset = Dataset(
                "postgres://playground_etl_20261210_d56f8ff038.cdm.f_order")

activity_log_dataset = Dataset(
                "postgres://playground_etl_20261210_d56f8ff038.cdm.f_activity")


customer_dataset = Dataset(
                "postgres://playground_etl_20261210_d56f8ff038.cmd.d_customer")

customer_research_dataset = Dataset(
                "postgres://playground_etl_20261210_d56f8ff038.cdm.f_customer_research") 