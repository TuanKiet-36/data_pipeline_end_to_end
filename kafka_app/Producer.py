import json
from confluent_kafka import Producer
from kafka_app.KafkaApp import KafkaApp

class AppProducer:
    def __init__(self,config,topic):
        self.config = config
        self.producer = Producer(self.config)
        self._kafka = KafkaApp(config)
        self.topic = topic
    def send(self,topic,key,data):
        if topic not in self._kafka.get_topics():
            print(f'Topic {topic} is not exists')
            return
        self.producer.produce(
            topic = topic,
            key = key,
            value = json.dumps(data,ensure_ascii=False).encode('utf-8')
        )
        self.producer.flush()

if __name__ == '__main__':
    from fake_orders.CreateOrder import createOrder
    config = {'bootstrap.servers':'localhost:29092'}
    producer = AppProducer(config=config)
    order = createOrder()
    producer.send(
        topic='Orders',
        key='TuanKiet',
        data=order
    )
    