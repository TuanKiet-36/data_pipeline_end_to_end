from OLTP.build import OLTP
from kafka_app.Producer import AppProducer
from kafka_app.Consumer import AppConsumer
from kafka_app.config import *
import json


postgres = OLTP(CONFIG_OLTP)
consumer = AppConsumer(CONFIG_CONSUMER_LOAD_OLTP,topics=['data_transform_oltp'])


while True:
    msg = consumer.consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(msg.error())
        continue
    data = msg.value().decode('utf-8')
    data = json.loads(data)
    postgres.load(data)
    consumer.consumer.commit(msg)
