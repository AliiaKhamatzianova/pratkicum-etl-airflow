from airflow.datasets import Dataset

order_log_dataset = Dataset(
                "postgres://rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net.cdm.f_order")

activity_log_dataset = Dataset(
                "postgres://rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net.cdm.f_activity")


customer_dataset = Dataset(
                "postgres://rc1d-lrnjl47orhgcgfb9.mdb.yandexcloud.net.cmd.d_customer")