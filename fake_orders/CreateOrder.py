import pandas as pd
import random
import uuid
from datetime import datetime
from fake_orders.config import *
from zoneinfo import ZoneInfo
df_products = pd.read_csv(DATA_PRODUCTS_PATH)
df_customers = pd.read_csv(DATA_CUSTOMERS_PATH,dtype={'phone':str})


def CreateProduct(n_products):
    result = []
    n_products = random.sample(range(49),n_products)
    quantity = random.randint(1,3)
    for i in n_products:
        result.append(
        {
            'product_id': int(df_products['product_id'][i]),
            'product_name':df_products['product_name'][i],
            'category': df_products['category'][i],
            'price_product': int(df_products['price'][i]),
            'quantity':quantity
        })
    return result

def CreateOrder():
    i = random.randint(0,9999)
    n_products = random.randint(1,5)
    device = random.sample(['mobile','desktop','tablet'],1)[0]
    return{
        'order_id': str(uuid.uuid4()),
        'order_time': datetime.now(ZoneInfo("Asia/Ho_Chi_Minh")).isoformat(),
        'user_name': df_customers['customer_name'][i],
        'user_phone':df_customers['phone'][i],
        'products': CreateProduct(n_products),
        'device': device
    }