from OLTP.build import OLTP
from kafka_app.Producer import AppProducer
from kafka_app.Consumer import AppConsumer
from kafka_app.config import *
import json
import random
from ODS.build import ODS

consumer = AppConsumer(CONFIG_CONSUMER_TRANSFORM_DATA_ODS,topics=['data_transform_oltp'])
producer = AppProducer(CONFIG_PRODUCER,topic='data_transform_ods')
ods = ODS(CONFIG_ODS)


while True:
    msg = consumer.consumer.poll(1.0)
    if msg is None:
        continue
    if msg.error():
        print(msg.error())
        continue
    data = msg.value().decode('utf-8')
    data = json.loads(data)
    data_transformed = ods.transform(data)
    producer.send(
        topic=producer.topic,
        key=str(random.randint(0,9)),
        data=data_transformed
    )
    consumer.consumer.commit(msg)
