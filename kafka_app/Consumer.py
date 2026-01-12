from confluent_kafka import Consumer
import json

class AppConsumer:
    def __init__(self,config,topics):
        self.consumer = Consumer(config)
        self.consumer.subscribe(topics)






if __name__ == "__main__":
    config = {
        'bootstrap.servers':'localhost:29092',
        'group.id': 'customers',
        'auto.offset.reset':'earliest'
    }
    topic_name = ['orders']
    consumer = AppConsumer(config=config,topics=topic_name)
    consumer.run()