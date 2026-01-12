from dotenv import load_dotenv
import os




JDBC_CLICKHOUSE="your_jdbc_clickhouse"
USER_CLICKHOUSE="default"
PASSWORD_CLICKHOUSE="your_pass_word_clickhouse"


properties = (
    "-Dlog4j.configurationFile=/opt/airflow/config/log4j2.properties "
    "--add-opens=java.base/jdk.internal.vm=ALL-UNNAMED "
)


PG_URL = "jdbc:postgresql://ods:5432/mydb"

PG_PROGS = {
    "user": "ods",
    "password": "ods",
    "driver": "org.postgresql.Driver"
}