from kafka_app.config import *
from kafka_app.KafkaApp import KafkaApp

bootstrap = KAFKA_BOOTSTRAP
topics = TOPIC_CREATE
print(KAFKA_BOOTSTRAP)
print(TOPIC_CREATE)
kafka = KafkaApp({'bootstrap.servers':KAFKA_BOOTSTRAP})
kafka.get_topics()

for topic in topics:
    kafka.create_topic(topic,partitions=10,replication_factor=1)