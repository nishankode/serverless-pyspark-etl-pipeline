from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("ETL Job").getOrCreate()

input_path = "s3://serverless-etl-demo-123456/input/"
output_path = "s3://serverless-etl-demo-123456/output/"

df = spark.read.csv(input_path, header=True, inferSchema=True)

filtered = df.filter(df.amount > 1000)

filtered.write.mode("overwrite").csv(output_path, header=True)

spark.stop()
