from OLTP.build import OLTP
from kafka_app.Producer import AppProducer
from kafka_app.Consumer import AppConsumer
from kafka_app.config import *
import json
import random


consumer = AppConsumer(CONFIG_CONSUMER_TRANSFORM_DATA_OLTP,topics=['data_raw'])
producer = AppProducer(CONFIG_PRODUCER,topic='data_transform_oltp')
postgres = OLTP(CONFIG_OLTP)


while True:
    msg = consumer.consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(msg.error())
        continue
    data = msg.value().decode('utf-8')
    data = json.loads(data)
    data_transformed = postgres.transform(data)
    producer.send(
        topic=producer.topic,
        key=str(random.randint(0,9)),
        data=data_transformed
    )
    print("Data transform is sent",data,flush=True)
    consumer.consumer.commit(msg)
