from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, TimestampType
from pyspark.sql import functions as F

# 1. Initialize Spark Session
spark = SparkSession.builder \
    .appName("Task_A1_Ingestion_Data_Quality") \
    .config("spark.sql.session.timeZone", "UTC") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# 2. Explicit Schema (No inferSchema)
schema = StructType([
    StructField("ride_id", StringType(), True),
    StructField("rideable_type", StringType(), True),
    StructField("started_at", TimestampType(), True),
    StructField("ended_at", TimestampType(), True),
    StructField("start_station_name", StringType(), True),
    StructField("start_station_id", StringType(), True),
    StructField("end_station_name", StringType(), True),
    StructField("end_station_id", StringType(), True),
    StructField("start_lat", DoubleType(), True),
    StructField("start_lng", DoubleType(), True),
    StructField("end_lat", DoubleType(), True),
    StructField("end_lng", DoubleType(), True),
    StructField("member_casual", StringType(), True)
])

# 3. Read all CSV parts from HDFS
raw_df = spark.read \
    .option("header", "true") \
    .schema(schema) \
    .csv("hdfs://namenode:8020/citibike/raw/*.csv")

raw_count = raw_df.count()
print(f"=== Raw rows loaded: {raw_count:,} ===")

# 4. Compute Derived Features (using Haversine built-in math functions for speed)
earth_radius_km = 6371.0

df_features = raw_df \
    .withColumn("duration_min", (F.unix_timestamp("ended_at") - F.unix_timestamp("started_at")) / 60.0) \
    .withColumn("date", F.to_date("started_at")) \
    .withColumn("hour_of_day", F.hour("started_at")) \
    .withColumn("day_of_week", F.dayofweek("started_at")) \
    .withColumn("is_weekend", F.when(F.col("day_of_week").isin([1, 7]), 1).otherwise(0)) \
    .withColumn("lat1", F.radians("start_lat")) \
    .withColumn("lon1", F.radians("start_lng")) \
    .withColumn("lat2", F.radians("end_lat")) \
    .withColumn("lon2", F.radians("end_lng")) \
    .withColumn("dlat", F.col("lat2") - F.col("lat1")) \
    .withColumn("dlon", F.col("lon2") - F.col("lon1")) \
    .withColumn("a", F.pow(F.sin(F.col("dlat") / 2), 2) +
                     F.cos(F.col("lat1")) * F.cos(F.col("lat2")) * F.pow(F.sin(F.col("dlon") / 2), 2)) \
    .withColumn("c", 2 * F.atan2(F.sqrt(F.col("a")), F.sqrt(1 - F.col("a")))) \
    .withColumn("distance_km", earth_radius_km * F.col("c")) \
    .withColumn("speed_kmh", F.when(F.col("duration_min") > 0, F.col("distance_km") / (F.col("duration_min") / 60.0)).otherwise(0.0)) \
    .drop("lat1", "lon1", "lat2", "lon2", "dlat", "dlon", "a", "c")

# 5. Count rows removed by each rule (individually)
cond_duration_short = (F.col("duration_min") < 1)
cond_duration_long = (F.col("duration_min") > 1440)
cond_missing_station = F.col("start_station_id").isNull() | F.col("end_station_id").isNull()
cond_missing_coords = (
    F.col("start_lat").isNull() | F.col("start_lng").isNull() |
    F.col("end_lat").isNull() | F.col("end_lng").isNull()
)
cond_speed_high = (F.col("speed_kmh") > 40)

print("--- Rows violating each rule ---")
print(f"Duration < 1 min:        {df_features.filter(cond_duration_short).count():,}")
print(f"Duration > 24 h (1440m): {df_features.filter(cond_duration_long).count():,}")
print(f"Missing station IDs:     {df_features.filter(cond_missing_station).count():,}")
print(f"Missing coordinates:     {df_features.filter(cond_missing_coords).count():,}")
print(f"Speed > 40 km/h:         {df_features.filter(cond_speed_high).count():,}")

# 6. Apply all filters together
clean_df = df_features.filter(
    ~cond_duration_short &
    ~cond_duration_long &
    ~cond_missing_station &
    ~cond_missing_coords &
    ~cond_speed_high
)

clean_count = clean_df.count()
dropped_count = raw_count - clean_count
print(f"=== Total rows dropped: {dropped_count:,} ===")
print(f"=== Rows remaining after cleaning: {clean_count:,} ===")

# 7. Save cleaned data as Parquet partitioned by date
clean_df.write \
    .mode("overwrite") \
    .partitionBy("date") \
    .parquet("hdfs://namenode:8020/citibike/clean")

print("=== Saved cleaned Parquet to hdfs://namenode:8020/citibike/clean ===")
spark.stop()