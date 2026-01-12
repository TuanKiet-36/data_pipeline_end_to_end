import os
from dotenv import load_dotenv

load_dotenv()
DATA_PRODUCTS_PATH = os.getenv('DATA_PRODUCTS_PATH','D:/Code/Project/streaming/fake_orders/source/products.csv')
DATA_CUSTOMERS_PATH = os.getenv('DATA_CUSTOMERS_PATH','D:/Code/Project/streaming/fake_orders/source/customers.csv')