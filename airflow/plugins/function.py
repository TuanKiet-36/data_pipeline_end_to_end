import os
def spark_to_ClickHouse(df,table,config_clickhouse):
    (
        df.write
        .format("jdbc") \
        .option("driver", "com.clickhouse.jdbc.ClickHouseDriver")
        .option("url", config_clickhouse['url'])
        .option("user", config_clickhouse['user'])
        .option("password", config_clickhouse['password'])
        .option("dbtable", table)
        .option("batchsize", "10000")
        .option("numPartitions", "1")
        .option("rewriteBatchedStatements", "true")
        .option("socket_timeout", "300000")
        .mode("append") \
        .save()
    )

def spark_to_csv(df,output_path,file_name):
    tmp_path = '/tmp/data'
    (
        df.write
        .option("header", True)
        .mode("overwrite")
        .csv(tmp_path)
    )
    part_file = next(
        f for f in os.listdir(tmp_path) 
        if f.startswith("part-") and f.endswith(".csv")
    )
    src = os.path.join(tmp_path, part_file)
    dst = os.path.join(output_path, file_name)
    if not os.path.exists(output_path):
        os.makedirs(output_path)

    with open(src, "r", encoding="utf-8") as f_in:
        content = f_in.read()
    with open(dst, "w", encoding="utf-8-sig") as f_out:
        f_out.write(content)
    # os.remove(tmp_path)