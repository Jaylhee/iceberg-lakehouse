from pyspark.sql import SparkSession
import os

os.environ['AWS_ACCESS_KEY_ID'] = 'minioadmin'
os.environ['AWS_SECRET_ACCESS_KEY'] = 'minioadmin'

spark = SparkSession.builder \
    .appName("IcebergOnMiniIO") \
    .config("spark.jars.packages", 
            "org.apache.hadoop:hadoop-aws:3.3.4,"
            "org.apache.iceberg:iceberg-spark-runtime-3.5_2.12:1.5.0") \
    .config("spark.sql.extensions", "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions") \
    .config("spark.sql.catalog.iceberg", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.iceberg.type", "hadoop") \
    .config("spark.sql.catalog.iceberg.warehouse", "s3a://warehouse/data/") \
    .config("spark.hadoop.fs.s3a.endpoint", "http://localhost:9000") \
    .config("spark.hadoop.fs.s3a.access.key", "minioadmin") \
    .config("spark.hadoop.fs.s3a.secret.key", "minioadmin") \
    .config("spark.hadoop.fs.s3a.path.style.access", "true") \
    .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem") \
    .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false") \
    .getOrCreate()

print("\n=== Creating Iceberg table ===")

try:
    # Create namespace (database)
    spark.sql("CREATE NAMESPACE IF NOT EXISTS iceberg.demo")
    spark.sql("USE iceberg.demo")
    print("✓ Namespace 'demo' created")
    
    # Create table
    spark.sql("""
        CREATE TABLE IF NOT EXISTS users (
            id INT,
            name STRING,
            created_at TIMESTAMP
        ) USING iceberg
    """)
    print("✓ Table 'users' created")
    
    # Insert data
    spark.sql("""
        INSERT INTO users VALUES 
            (1, 'Alice', CURRENT_TIMESTAMP()),
            (2, 'Bob', CURRENT_TIMESTAMP()),
            (3, 'Charlie', CURRENT_TIMESTAMP())
    """)
    print("✓ Data inserted")
    
    # Query
    print("\n=== Query results ===")
    spark.sql("SELECT * FROM users").show()
    
    print("\n✅ SUCCESS! Iceberg on MiniIO is finally working!")
    print("📁 Data location: s3a://warehouse/data/demo/users/")
    print("🔗 MiniIO console: http://localhost:9001")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    
spark.stop()
