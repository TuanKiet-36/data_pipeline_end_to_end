import psycopg2
import json
import pandas as pd
from pandas import to_datetime
def writeJsonl(data,path):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")


class ODS:
    def __init__(self,config):
        self.conn = psycopg2.connect(        
            host=config['host'],
            port=config['port'],
            database=config['database'],
            user=config['user'],
            password=config['password'],
            options=f"-c search_path={config['schema']}"
        )
        self.cur = self.conn.cursor()


    def transform(self,data):
        date = to_datetime(data['order']['order_time'])
        day = date.day
        month = date.month
        year = date.year
        date_key = int(f'{day}{month}{year}')

        user = data['user']
        order = data['order']
        products = data['ordered_products']

        if user is None:
            self.cur.execute(
                """
                SELECT user_key
                FROM dim_users
                WHERE user_id = %s
                """,(order['user_id'],)
            )   
            user_key= self.cur.fetchone()[0]
            dim_user = None
        else:
            self.cur.execute(
                """
                SELECT count(user_key)
                FROM dim_users
                """)
            
            user_key= self.cur.fetchone()[0]+1
            dim_user = {
                'user_key':user_key,
                'user_id':user['user_id'],
                'user_name':user['user_name'],
                'user_phone':user['user_phone'],
                'sign_up_date_key':date_key,
                'sign_up_date':date.isoformat()
            }




        self.cur.execute(
            """
            SELECT device_key
            FROM dim_device
            WHERE device_name = %s
            """,(order['device'],)
            )
        device_key= self.cur.fetchone()[0]

        fact_order = {
            'order_id':order['order_id'],
            'user_key':user_key,
            'device_key':device_key,
            'order_date_key':date_key,
            'order_time':order['order_time'],
            'total_price':order['total_price']
        }


        
        ordered_products = []
        total_price = 0
        for product in products:
            ordered_product = {
                'order_id':product['order_id'],
                'product_key':product['product_id'],
                'user_key':user_key,
                'order_date_key':date_key,
                'quantity':product['quantity'],
                'price_product':product['price_product']
            }
            ordered_products.append(ordered_product)
            total_price += product['price_product']*product['quantity']

    


        return {'dim_user':dim_user,
                'fact_order':fact_order,
                'ordered_products':ordered_products}


    def load_users(self,data):
        if data == None:
            return
        self.cur.execute(
            """
            INSERT INTO dim_users (
                user_key,
                user_id,
                user_name,
                user_phone,
                sign_up_date_key,
                sign_up_date
            )
            VALUES (%s, %s, %s, %s,%s,%s)
            ON CONFLICT (user_phone)
            DO NOTHING;
            """,(data['user_key'],
                 data['user_id'],
                 data['user_name'],
                 data['user_phone'],
                 data['sign_up_date_key'],
                 data['sign_up_date'])
        )

    def load_fact_orders(self,data):
        self.cur.execute(
            """
            INSERT INTO fact_orders (
                order_id,
                user_key,
                device_key,
                order_date_key,
                order_time,
                total_price

            )
            VALUES (%s, %s, %s,%s,%s,%s)
            """,(data['order_id'],
                 data['user_key'],
                 data['device_key'],
                 data['order_date_key'],
                 data['order_time'],
                 data['total_price'])
        )


    def load_ordered_products(self,data):
        self.cur.execute(
            """
            INSERT INTO fact_ordered_products
            (
                order_id,
                product_key,
                user_key,
                order_date_key,
                quantity,
                price_product
            )
            VALUES (%s,%s,%s,%s,%s,%s)
            """,(data['order_id'],
                 data['product_key'],
                 data['user_key'],
                 data['order_date_key'],
                 data['quantity'],
                 data['price_product'])
        )

    
    def insert_dim_date(self,date):
        try:
            day = date.day
            month = date.month
            year = date.year
            weekday = date.weekday()
            date_key = int(f'{day}{month}{year}')
            self.cur.execute(
                """
                INSERT INTO dim_date(
                    date_key,
                    full_date,
                    year,
                    month,
                    day,
                    weekday
                )
                VALUES(%s,%s,%s,%s,%s,%s)
                """,(date_key,
                    date.date(),
                    year,
                    month,
                    day,
                    weekday)
            )
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(e)
    
    def insert_dim_products(self,path):
        df = pd.read_csv(path)
        try:
            for i in range (len(df)):
                self.cur.execute(
                    """
                    INSERT INTO dim_products(
                        product_key,
                        product_name,
                        category,
                        price
                    )
                    VALUES(%s,%s,%s,%s)
                    """,(
                        int(df['product_id'][i]),
                        df['product_name'][i],
                        df['category'][i],
                        int(df['price'][i])
                        )
                )
            self.conn.commit()
        except Exception as e:
            print(e)
            self.conn.rollback()



    def load(self,data):
        try:
            self.load_users(data['dim_user'])
            self.load_fact_orders(data['fact_order'])
            for order_product in data['ordered_products']:
                self.load_ordered_products(order_product)
            self.conn.commit()
        except Exception as e:
            self.conn.rollback()
            print(e)

    def backup(path_raw):
        with open(r"D:\Code\Project\streaming\data\raw\2026-01-08\raw_data.jsonl", "r", encoding="utf-8") as f:
            for line in f:
                record = json.loads(line)
                print(record)
        
    def disconnect(self):
        if self.cur:
            self.cur.close()
        if self.conn:
            self.conn.close()
        
        



if __name__ == "__main__":
    from fake_orders.CreateOrder import CreateOrder
    order = CreateOrder()
    config = {
        'host':'localhost',
        'port':5432,
        'database':'postgres',
        'user':'postgres',
        'password':'030603',
        'schema':'ods'
    }
    order = CreateOrder()
    postgres = ODS(config)
    data = postgres.transform(order)
    postgres.load_users(data['user'])
    postgres.load_orders(data['order'])
    for product in data['ordered_products']:
        postgres.load_ordered_products(product)
    postgres.conn.commit()