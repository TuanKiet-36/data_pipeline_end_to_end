from airflow.sdk import dag,task
from datetime import datetime,timedelta
from pyspark.sql import SparkSession
import sys
import os
from pendulum import timezone
sys.path.append("/opt/airflow")


from plugins.config import *
from plugins.function import spark_to_ClickHouse


hcm_tz = timezone("Asia/Ho_Chi_Minh")
os.environ["SPARK_SUBMIT_OPTS"] = properties
sys.stderr = open(os.devnull, "w")
spark = (
    SparkSession.builder
    .appName("PostgresToClickHouse")
    .config(
        "spark.jars",
        "./jar/postgresql-42.7.7.jar,./jar/clickhouse-jdbc-0.6.2-all.jar"
    )
    .getOrCreate()
)
config_clickhouse = {
    'url':JDBC_CLICKHOUSE,
    'user':USER_CLICKHOUSE,
    'password':PASSWORD_CLICKHOUSE
}
pg_url = PG_URL
pg_props = PG_PROGS
default_args = {
    "retries": 5,   
    "retry_delay": timedelta(minutes=15),
}

@dag(
    dag_id = "Load_OLAP",
    start_date = datetime(2026, 1, 12),
    schedule = '@daily',
    catchup = False
)
def my_dag():
    @task
    def load_users(logical_date):
        date = logical_date.in_timezone(hcm_tz) - timedelta(days=1)
        day = date.day
        month = date.month
        year = date.year
        weekday = date.weekday()
        date_key = int(f'{day}{month}{year}')
        df = spark.read.jdbc(
            url=pg_url,
            table=
            f"""
            (
                SELECT *
                FROM public.dim_users
                WHERE sign_up_date_key = {date_key}
            ) as customers_date
            """
            ,
            properties=pg_props
        )
        df.show()
        spark_to_ClickHouse(df,'default.dim_users',config_clickhouse)
    @task
    def load_fact_orders(logical_date):
        date = logical_date.in_timezone(hcm_tz) - timedelta(days=1)
        day = date.day
        month = date.month
        year = date.year
        weekday = date.weekday()
        date_key = int(f'{day}{month}{year}')
        df = spark.read.jdbc(
            url=pg_url,
            table=f"""
            (
                SELECT *
                FROM public.fact_orders
                WHERE order_date_key = {date_key}
            )as orders_date
            """
            ,
            properties=pg_props
        )
        df.show()
        spark_to_ClickHouse(df,'default.fact_orders',config_clickhouse)

    @task
    def load_fact_ordered_products(logical_date):
        date = logical_date.in_timezone(hcm_tz) - timedelta(days=1)
        day = date.day
        month = date.month
        year = date.year
        weekday = date.weekday()
        date_key = int(f'{day}{month}{year}')
        df = spark.read.jdbc(
            url=pg_url,
            table=
            f"""
            (
                SELECT *
                FROM public.fact_ordered_products
                WHERE order_date_key = {date_key}
            ) as ordered_pruduct_date
            """,
            properties=pg_props
        )
        df.show()
        spark_to_ClickHouse(df,'default.fact_ordered_products',config_clickhouse)
    load_fact_orders()


my_dag()

