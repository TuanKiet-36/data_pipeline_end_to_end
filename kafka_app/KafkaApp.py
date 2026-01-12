from confluent_kafka.admin import AdminClient, NewTopic

class KafkaApp:
    def __init__(self,config):
        self.config = config
        self.admin = AdminClient({'bootstrap.servers':self.config['bootstrap.servers']})
    def create_topic(self,topic_name,partitions,replication_factor):
        if topic_name not in self.get_topics():
            self.admin.create_topics([NewTopic(topic_name, num_partitions=partitions, replication_factor=replication_factor)],operation_timeout=30)
        else:
            print(f'The topic {topic_name} is exists')
    def detele_topic(self,list_topics):
        self.admin.delete_topics(list_topics,operation_timeout=30)
    def get_topics(self):
        return list(self.admin.list_topics().topics.keys())

    
if __name__ == '__main__':
    kafka = KafkaApp({'bootstrap.servers':'localhost:29092'})
    kafka.create_topic('Orders',10,1)


