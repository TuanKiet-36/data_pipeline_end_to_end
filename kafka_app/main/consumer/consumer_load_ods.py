from kafka_app.Consumer import AppConsumer
import json
from OLTP.build import OLTP
from ODS.build import ODS
from kafka_app.config import *
from pandas import to_datetime
import os


consumer = AppConsumer(CONFIG_CONSUMER_LOAD_ODS,topics=['data_transform_ods'])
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
    ods.load(data)





