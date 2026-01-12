from OLTP.build import OLTP
from kafka_app.Producer import AppProducer
from kafka_app.Consumer import AppConsumer
from kafka_app.config import *
import json
from pandas import to_datetime


consumer = AppConsumer(CONFIG_CONSUMER_WRITE_JSONL_DATA_ODS,topics=['data_transform_ods'])

def writeJsonl(data,path):
    if data == None:
        return
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")


def writeJsonl_processed(data):
    path = DATA_TRANSFORMED_ODS_PATH
    print(path)
    date = to_datetime(data['fact_order']['order_time']).date()
    path += f'/{str(date)}'
    if not os.path.exists(path):
        os.makedirs(path)

    path_customers = path + '/dim_users.jsonl'
    path_orders = path + '/fact_orders.jsonl'
    path_ordered_products = path + '/fact_ordered_products.jsonl'
    writeJsonl(data['dim_user'],path_customers)
    writeJsonl(data['fact_order'],path_orders)
    for ordered_product in data['ordered_products']:
        writeJsonl(ordered_product,path_ordered_products)


while True:
    msg = consumer.consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(msg.error())
        continue
    data = msg.value().decode('utf-8')
    data = json.loads(data)
    print('Get data',data,flush=True)
    writeJsonl_processed(data)
    consumer.consumer.commit(msg)