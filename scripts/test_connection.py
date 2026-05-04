from pyspark.sql import SparkSession
import os

# 1. Start the Session with the Package
# Use version 3.3.4 as a safe default; adjust if your Spark is very old or very new.
spark = SparkSession.builder \
    .appName("MinIO_Final_Test") \
    .config("spark.jars.packages", "org.apache.hadoop:hadoop-aws:3.3.4") \
    .getOrCreate()

# 2. Force configurations into the Hadoop Context
# This bypasses issues where .config() calls are ignored.
h_conf = spark._jsc.hadoopConfiguration()
h_conf.set("fs.s3a.endpoint", "http://localhost:9000")
h_conf.set("fs.s3a.access.key", "minioadmin")
h_conf.set("fs.s3a.secret.key", "minioadmin")
h_conf.set("fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
h_conf.set("fs.s3a.path.style.access", "true")
h_conf.set("fs.s3a.connection.ssl.enabled", "false")
h_conf.set("fs.AbstractFileSystem.s3a.impl", "org.apache.hadoop.fs.s3a.S3A")

try:
    print("--- Debugging Config ---")
    print(f"S3A Impl in Spark: {h_conf.get('fs.s3a.impl')}")
    
    # 3. Create Data
    df = spark.range(5)

    # 4. Write to MinIO
    print("--- Writing to s3a://warehouse/test_output ---")
    df.write.mode("overwrite").parquet("s3a://warehouse/test_output")

    # 5. Read back
    result = spark.read.parquet("s3a://warehouse/test_output")
    print(f"✅ SUCCESS! Row count: {result.count()}")
    result.show()

except Exception as e:
    print(f"❌ ERROR: {e}")

finally:
    spark.stop()
