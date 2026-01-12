from kafka_app.Producer import AppProducer
import random
import time
from kafka_app.config import *
from fake_orders.CreateOrder import CreateOrder

config_producer = CONFIG_PRODUCER
topic = TOPIC_SEND_DATA_RAW
producer = AppProducer(config=config_producer,topic='data_raw')

while True:
    order = CreateOrder()
    try:
        producer.send(
            topic=producer.topic,
            key=str(random.randint(0,9)),
            data=order
        )
        print('Data raw is sent:\n',order,flush=True)
    except Exception as e:
        print(e)
    time_sleep = random.randint(30,120)
    time.sleep(time_sleep)