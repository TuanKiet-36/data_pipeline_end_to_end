import os
from dotenv import load_dotenv

load_dotenv()

KAFKA_BOOTSTRAP = os.getenv('KAFKA_BOOTSTRAP',
                            'localhost:29092')

DATA_RAW_PATH = os.getenv('DATA_RAW_PATH',
                          'D:/Code/Project/streaming/data/raw')

DATA_TRANSFORMED_OLTP_PATH = os.getenv('DATA_TRANSFORMED_OLTP_PATH',
                          'D:/Code/Project/streaming/data/transformed/OLTP')


DATA_TRANSFORMED_ODS_PATH = os.getenv('DATA_TRANSFORMED_ODS_PATH',
                          'D:/Code/Project/streaming/data/transformed/OLTP')



TOPIC_CREATE = ['data_raw','data_transform_oltp','data_transform_ods']

TOPIC_SEND_DATA_RAW= 'data_raw'
TOPIC_SEND_DATA_TRANSFORM_OLTP = 'data_transform_oltp'
TOPIC_SEND_DATA_TRANSFORM_ODS = 'data_transform_ods'


TOPIC_GET_DATA_RAW = ['data_raw']
TOPIC_GET_DATA_TRANSFORM_OLTP = ['data_transform_oltp']
TOPIC_GET_DATA_TRANSFORM_ODS = ['data_transform_ods']



CONFIG_PRODUCER = {'bootstrap.servers':'kafka:9092'}


CONFIG_CONSUMER_TRANSFORM_DATA_OLTP = {'bootstrap.servers':'kafka:9092',
                   'group.id': 'transform_oltp',
                   'auto.offset.reset':'earliest'}

CONFIG_CONSUMER_TRANSFORM_DATA_ODS = {'bootstrap.servers':'kafka:9092',
                   'group.id': 'transform_ods',
                   'auto.offset.reset':'earliest'}

CONFIG_CONSUMER_LOAD_OLTP = {'bootstrap.servers':'kafka:9092',
                   'group.id': 'load-oltp',
                   'auto.offset.reset':'earliest'}

CONFIG_CONSUMER_LOAD_ODS = {'bootstrap.servers':'kafka:9092',
                   'group.id': 'load-ods',
                   'auto.offset.reset':'earliest'}

CONFIG_CONSUMER_WRITE_JSONL_DATA_RAW = {'bootstrap.servers':'kafka:9092',
                   'group.id': 'write_data_raw',
                   'auto.offset.reset':'earliest'}


CONFIG_CONSUMER_WRITE_JSONL_DATA_OLTP = {'bootstrap.servers':'kafka:9092',
                   'group.id': 'write_data_oltp',
                   'auto.offset.reset':'earliest'}

CONFIG_CONSUMER_WRITE_JSONL_DATA_ODS = {'bootstrap.servers':'kafka:9092',
                   'group.id': 'write_data_ods',
                   'auto.offset.reset':'earliest'}




HOST = os.getenv('HOST','localhost')
PORT = 5432
DATABASE = os.getenv('DATABASE','postgres')
USER = os.getenv('USER','postgres')
PASSWORD = os.getenv('PASSWORD','030603')
SCHEMA = os.getenv('SCHEMA','commerce')

CONFIG_OLTP = {
    'host':'oltp',
    'port':5432,
    'database':'mydb',
    'user':'oltp',
    'password':'oltp',
    'schema':'public'
}



CONFIG_ODS = {
    'host':'ods',
    'port':5432,
    'database':'mydb',
    'user':'ods',
    'password':'ods',
    'schema':'public'
}

