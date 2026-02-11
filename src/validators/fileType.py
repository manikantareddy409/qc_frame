import os
def fileType(path,spark):
    dfs = []
    file_type = []
    for file in os.listdir(path):
        full_path = os.path.join(path, file)

        if file.endswith(".csv"):
            df = spark.read.option("header", "true").csv(full_path)
            file_type.append(f"{file} is csv file")
        elif file.endswith(".json"):
            df = spark.read.json(full_path)
        elif file.endswith(".parquet"):
            df = spark.read.parquet(full_path)
        elif file.endswith(".orc"):
            df = spark.read.orc(full_path)
        elif file.endswith(".avro"):
            df = spark.read.format("avro").load(full_path)
        else:
            continue
    return df