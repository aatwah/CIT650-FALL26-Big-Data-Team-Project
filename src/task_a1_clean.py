from pyspark.sql import SparkSession
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, TimestampType
from pyspark.sql import functions as F

# 1. Initialize Spark Session with UTC timezone for consistent timestamp parsing
spark = SparkSession.builder \
    .appName("Task_A1_Ingestion_Data_Quality") \
    .config("spark.sql.session.timeZone", "UTC") \
    .getOrCreate()

# Reduce verbose Spark INFO logs so only warnings and errors appear
spark.sparkContext.setLogLevel("WARN")

# 2. Define explicit schema upfront (avoids slow inferSchema pass over all CSVs)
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

# 3. Read all raw CSV files from the HDFS directory (no wildcard avoids FileStreamSink warning)
raw_df = spark.read \
    .option("header", "true") \
    .schema(schema) \
    .csv("hdfs://namenode:8020/citibike/raw")

# 4. Compute derived time, distance (Haversine formula), and speed features
earth_radius_km = 6371.0

df_features = (
    raw_df
    # Calculate trip duration in minutes and extract calendar/time features
    .withColumn("duration_min", (F.unix_timestamp("ended_at") - F.unix_timestamp("started_at")) / 60.0)
    .withColumn("date", F.to_date("started_at"))
    .withColumn("hour_of_day", F.hour("started_at"))
    .withColumn("day_of_week", F.dayofweek("started_at"))
    .withColumn("is_weekend", F.when(F.col("day_of_week").isin([1, 7]), 1).otherwise(0))
    # Convert start/end coordinates from degrees to radians for Haversine distance
    .withColumn("lat1", F.radians("start_lat"))
    .withColumn("lon1", F.radians("start_lng"))
    .withColumn("lat2", F.radians("end_lat"))
    .withColumn("lon2", F.radians("end_lng"))
    .withColumn("dlat", F.col("lat2") - F.col("lat1"))
    .withColumn("dlon", F.col("lon2") - F.col("lon1"))
    .withColumn("a", F.pow(F.sin(F.col("dlat") / 2), 2) +
                     F.cos(F.col("lat1")) * F.cos(F.col("lat2")) * F.pow(F.sin(F.col("dlon") / 2), 2))
    .withColumn("c", 2 * F.atan2(F.sqrt(F.col("a")), F.sqrt(1 - F.col("a"))))
    # Compute straight-line distance (km) and average speed (km/h), then drop helper trig columns
    .withColumn("distance_km", earth_radius_km * F.col("c"))
    .withColumn("speed_kmh", F.when(F.col("duration_min") > 0, F.col("distance_km") / (F.col("duration_min") / 60.0)).otherwise(0.0))
    .drop("lat1", "lon1", "lat2", "lon2", "dlat", "dlon", "a", "c")
)

# 5. Define data quality rules (invalid row conditions)
cond_duration_short = (F.col("duration_min") < 1)
cond_duration_long = (F.col("duration_min") > 1440)
cond_missing_station = F.col("start_station_id").isNull() | F.col("end_station_id").isNull()
cond_missing_coords = (
    F.col("start_lat").isNull() | F.col("start_lng").isNull() |
    F.col("end_lat").isNull() | F.col("end_lng").isNull()
)
cond_speed_high = (F.col("speed_kmh") > 40)

# Combined condition for rows that pass all quality checks
is_clean = (
    ~cond_duration_short &
    ~cond_duration_long &
    ~cond_missing_station &
    ~cond_missing_coords &
    ~cond_speed_high
)

# Compute raw, per-rule violation, and clean row counts in a single scan to save time and memory
stats = df_features.agg(
    F.count("*").alias("raw_count"),
    F.sum(F.when(cond_duration_short, 1).otherwise(0)).alias("short_cnt"),
    F.sum(F.when(cond_duration_long, 1).otherwise(0)).alias("long_cnt"),
    F.sum(F.when(cond_missing_station, 1).otherwise(0)).alias("missing_station_cnt"),
    F.sum(F.when(cond_missing_coords, 1).otherwise(0)).alias("missing_coords_cnt"),
    F.sum(F.when(cond_speed_high, 1).otherwise(0)).alias("speed_high_cnt"),
    F.sum(F.when(is_clean, 1).otherwise(0)).alias("clean_count"),
).collect()[0]

raw_count = stats["raw_count"]
clean_count = stats["clean_count"]
dropped_count = raw_count - clean_count

# Print data quality summary report
print(f"=== Raw rows loaded: {raw_count:,} ===")
print("--- Rows violating each rule ---")
print(f"Duration < 1 min:        {stats['short_cnt']:,}")
print(f"Duration > 24 h (1440m): {stats['long_cnt']:,}")
print(f"Missing station IDs:     {stats['missing_station_cnt']:,}")
print(f"Missing coordinates:     {stats['missing_coords_cnt']:,}")
print(f"Speed > 40 km/h:         {stats['speed_high_cnt']:,}")
print(f"=== Total rows dropped: {dropped_count:,} ===")
print(f"=== Rows remaining after cleaning: {clean_count:,} ===")

# 6. Filter to clean rows and save as Parquet partitioned by date
clean_df = df_features.filter(is_clean)

# Sort within each partition by date (no shuffle) so only one Parquet writer stays open per task
clean_df.sortWithinPartitions("date") \
    .write \
    .mode("overwrite") \
    .partitionBy("date") \
    .parquet("hdfs://namenode:8020/citibike/clean")

print("=== Saved cleaned Parquet to hdfs://namenode:8020/citibike/clean ===")

# 7. Write the Markdown summary report to /tmp/task_a1_summary.md inside the container
try:
    hadoop_conf = spark._jsc.hadoopConfiguration()
    hdfs_raw_path = spark._jvm.org.apache.hadoop.fs.Path("hdfs://namenode:8020/citibike/raw")
    raw_bytes = hdfs_raw_path.getFileSystem(hadoop_conf).getContentSummary(hdfs_raw_path).getLength()
    raw_size_str = f"`{raw_bytes:,}` bytes (~{raw_bytes / 1e9:.1f} GB)"
except Exception:
    raw_size_str = "N/A"

summary_md = f"""# Task A1: Ingestion & Data Quality Summary

- **Dataset:** Citi Bike NYC System Data (Jan–Jul 2025)
- **Raw bytes loaded into HDFS (`/citibike/raw`):** {raw_size_str}
- **Output Path (Cleaned Parquet partitioned by date):** `hdfs://namenode:8020/citibike/clean`

## Row Counts & Data Quality Rules

| Metric | Count |
| :--- | :--- |
| **Raw rows loaded** | `{raw_count:,}` |
| Duration < 1 min | `{stats['short_cnt']:,}` |
| Duration > 24 h (1440 min) | `{stats['long_cnt']:,}` |
| Missing station IDs | `{stats['missing_station_cnt']:,}` |
| Missing coordinates | `{stats['missing_coords_cnt']:,}` |
| Speed > 40 km/h | `{stats['speed_high_cnt']:,}` |
| **Total rows dropped** | **`{dropped_count:,}`** |
| **Rows remaining after cleaning** | **`{clean_count:,}`** |
"""

with open("/tmp/task_a1_summary.md", "w", encoding="utf-8") as f:
    f.write(summary_md)

print("=== Saved summary report to /tmp/task_a1_summary.md ===")

# Stop the Spark session and release cluster resources
spark.stop()