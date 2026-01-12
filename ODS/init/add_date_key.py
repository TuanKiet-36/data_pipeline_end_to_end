from datetime import datetime,timedelta



CONFIG_ODS = {
    'host':'ods',
    'port':5432,
    'database':'mydb',
    'user':'ods',
    'password':'ods',
    'schema':'public'
}

from ODS.build import ODS

while True:
    try:
        ods = ODS(config= CONFIG_ODS)
        for i in range(10):
            ods.insert_dim_date(datetime.now()+timedelta(days=i))
        break
    except:
        pass