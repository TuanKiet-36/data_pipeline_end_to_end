from OLTP.build import OLTP
from kafka_app.Producer import AppProducer
from kafka_app.Consumer import AppConsumer
from kafka_app.config import *
import json
from pandas import to_datetime


consumer = AppConsumer(CONFIG_CONSUMER_WRITE_JSONL_DATA_RAW,topics=TOPIC_GET_DATA_RAW)


def writeJsonl(data,path):
    if data == None:
        return
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")

def writeJsonl_raw(data):
    path = DATA_RAW_PATH
    date = to_datetime(data['order_time']).date()
    path += f'/{str(date)}'
    if not os.path.exists(path):
        os.makedirs(path)
    path = path + '/raw_data.jsonl'
    writeJsonl(data,path)

while True:
    msg = consumer.consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(msg.error())
        continue
    data = msg.value().decode('utf-8')
    data = json.loads(data)
    writeJsonl_raw(data)
    consumer.consumer.commit(msg)
