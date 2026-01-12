import psycopg2, uuid
import json
def writeJsonl(data,path):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")


class OLTP:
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
        self.cur.execute(
            """
            SELECT user_id
            FROM users
            WHERE user_phone = %s
            """,(data['user_phone'],)
            )
        result = self.cur.fetchone()
        if result == None:
            user_id = str(uuid.uuid4())
            user = {
                'user_id':user_id,
                'user_name':data['user_name'],
                'user_phone':data['user_phone'],
                'sign_up_date':data['order_time']
            }
        else:
            user_id = result[0]
            user = None

        

        ordered_products = []
        products = data['products']
        total_price = 0
        for product in products:
            ordered_product = {
                'order_id':data['order_id'],
                'product_id':product['product_id'],
                'quantity':product['quantity'],
                'price_product':product['price_product']
            }
            ordered_products.append(ordered_product)
            total_price += product['price_product']*product['quantity']

    
        order = {
            'order_id':data['order_id'],
            'user_id':user_id,
            'total_price':total_price,
            'device':data['device'],
            'order_time':data['order_time']
        }


        return {'user':user,
                'order':order,
                'ordered_products':ordered_products}


    def load_users(self,data):
        if data == None:
            return
        self.cur.execute(
            """
            INSERT INTO users (
                user_id,
                user_name,
                user_phone,
                sign_up_date
            )
            VALUES (%s, %s, %s, %s)
            """,(data['user_id'],
                 data['user_name'],
                 data['user_phone'],
                 data['sign_up_date'])
        )

    def load_orders(self,data):
        self.cur.execute(
            """
            INSERT INTO orders (
                order_id,
                user_id,
                total_price,
                device,
                order_time

            )
            VALUES (%s, %s, %s,%s,%s)
            """,(data['order_id'],
                data['user_id'],
                data['total_price'],
                data['device'],
                data['order_time'])
        )
        self.conn.commit()

    def load_ordered_products(self,data):
        self.cur.execute(
            """
            INSERT INTO ordered_products
            (
                order_id,
                product_id,
                quantity,
                price_product
            )
            VALUES (%s,%s,%s,%s)
            """,(data['order_id'],
                 data['product_id'],
                 data['quantity'],
                 data['price_product'])
        )

    def load(self,data):
        try:
            self.load_users(data['user'])
            self.load_orders(data['order'])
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
        'schema':'commerce'
    }
    order = CreateOrder()
    postgres = OLTP(config)
    data = postgres.transform(order)
    postgres.load_users(data['user'])
    postgres.load_orders(data['order'])
    for product in data['ordered_products']:
        postgres.load_ordered_products(product)
    postgres.conn.commit()