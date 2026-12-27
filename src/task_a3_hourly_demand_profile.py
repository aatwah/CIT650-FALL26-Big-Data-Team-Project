from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window
from pyspark.sql.functions import sum, lit

# 1. Initialize Spark Session for single-worker Docker setup
spark = SparkSession.builder \
    .appName("Task_A3_Hourly_Demand_Profile") \
    .config("spark.sql.session.timeZone", "UTC") \
    .config("spark.sql.shuffle.partitions", "64") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

INPUT_PATH = "file:///tmp/citibike_extracted/*.csv"
OUTPUT_PATH = "/tmp/task_a3_hourly_demand_profile.md"
HDFS_BASE = "hdfs://namenode:8020/citibike/results"

# 2. Read only the columns needed from the CSV dataset
df = (
    spark.read
    .option("header", True)
    .option("inferSchema", False)
    .csv(INPUT_PATH)
    .select("started_at", "member_casual")
)

# 3. Parse timestamps and filter valid rider types
prepared_df = (
    df.select(
        F.to_timestamp("started_at", "yyyy-MM-dd HH:mm:ss.SSS").alias("started_at"),
        F.lower(F.trim(F.col("member_casual"))).alias("member_casual")
    )
    .filter(F.col("started_at").isNotNull())
    .filter(F.col("member_casual").isin("member", "casual"))
)

# 4. Extract hour and classify weekdays and weekends
# Spark dayofweek: Sunday=1, Saturday=7
enriched_df = (
    prepared_df
    .withColumn("hour_of_day", F.hour("started_at"))
    .withColumn("is_weekend", F.dayofweek("started_at").isin(1, 7))
    .withColumn(
        "day_type",
        F.when(F.col("is_weekend"), "Weekend").otherwise("Weekday")
    )
)

# 5. Build hourly demand using the required pivot() technique
from pyspark.sql.functions import (
    col,
    hour,
    dayofweek,
    when,
    count,
    lower,
    trim
)

# -----------------------------------------
# Prepare data for hourly demand analysis
# -----------------------------------------

df = df.withColumn(
    "started_at",
    col("started_at").cast("timestamp")
)

df = df.withColumn(
    "member_casual",
    lower(trim(col("member_casual")))
)

# Extract hour of day (0-23)
df = df.withColumn(
    "hour_of_day",
    hour(col("started_at"))
)

# Identify weekends
df = df.withColumn(
    "is_weekend",
    dayofweek(col("started_at")).isin(1, 7)
)

# Categorize days
df = df.withColumn(
    "day_type",
    when(col("is_weekend"), "Weekend")
    .otherwise("Weekday")
)

# Keep valid records
df = df.filter(
    col("started_at").isNotNull()
    & col("member_casual").isin("member", "casual")
)

# -----------------------------------------
# Hourly Demand Aggregation
# -----------------------------------------
df.printSchema()
df.select(
    "started_at",
    "member_casual",
    "hour_of_day",
    "day_type"
).show(10, truncate=False)


hourly_demand = (
    df.groupBy("day_type", "hour_of_day")
      .pivot("member_casual", ["member", "casual"])
      .agg(count("started_at"))
      .fillna(0)
      .orderBy("day_type", "hour_of_day")
)

# Display results
hourly_demand.show(50, truncate=False)

# 6. Convert pivoted rider columns into rows for ranking
ranking_df = (
    hourly_demand
    .select(
        "day_type",
        "hour_of_day",
        F.explode(F.array(
            F.struct(
                F.lit("member").alias("rider_type"),
                F.col("member").alias("trip_count")
            ),
            F.struct(
                F.lit("casual").alias("rider_type"),
                F.col("casual").alias("trip_count")
            )
        )).alias("rider_data")
    )
    .select("day_type", "hour_of_day", "rider_data.*")
)

# 7. Rank hours within the four day-type/rider-type combinations
# Break ties by choosing the earliest hour
peak_window = Window.partitionBy("day_type", "rider_type").orderBy(
    F.desc("trip_count"), F.asc("hour_of_day")
)

peak_hours_df = (
    ranking_df
    .withColumn("hour_rank", F.row_number().over(peak_window))
    .filter((F.col("hour_rank") == 1) & (F.col("trip_count") > 0))
    .select("day_type", "rider_type", "hour_of_day", "trip_count")
    .orderBy("day_type", "rider_type")
)

print("=== Peak Hours ===")
peak_hours_df.show(4, truncate=False)

# 8. Calculate total trip counts from the aggregated hourly results
summary_df = (
    ranking_df
    .groupBy("day_type", "rider_type")
    .agg(F.sum("trip_count").alias("total_trips"))
    .orderBy("day_type", "rider_type")
)

print("=== Total Trip Counts ===")
summary_df.show(4, truncate=False)

# 9. Save all three result tables to HDFS as Parquet
hourly_demand.coalesce(1).write \
    .mode("overwrite") \
    .parquet(f"{HDFS_BASE}/task_a3_hourly_demand")

peak_hours_df.coalesce(1).write \
    .mode("overwrite") \
    .parquet(f"{HDFS_BASE}/task_a3_peak_hours")

summary_df.coalesce(1).write \
    .mode("overwrite") \
    .parquet(f"{HDFS_BASE}/task_a3_trip_summary")

print(f"=== Saved Parquet results to {HDFS_BASE}/ ===")

# 10. Collect only the small result tables for the Markdown report
hourly_rows = hourly_demand.collect()
peak_rows = peak_hours_df.collect()
summary_rows = summary_df.collect()

def format_hour(hour):
    return f"{hour:02d}:00 - {hour:02d}:59"

lines = [
    "# Task A3: Hourly Demand Profile",
    "",
    f"- **Source:** `{INPUT_PATH}`",
    f"- **HDFS Output:** `{HDFS_BASE}`",
    "- **Rider types:** Member and Casual",
    "- **Weekdays:** Monday to Friday",
    "- **Weekends:** Saturday and Sunday",
    "- **Measure:** Number of trip starts",
    "",
    "## 1. Total Trip Counts",
    "",
    "| Day Type | Rider Type | Total Trips |",
    "| :--- | :--- | ---: |",
]

for r in summary_rows:
    lines.append(
        f"| {r['day_type']} | {r['rider_type']} | {r['total_trips']:,} |"
    )

lines.extend([
    "",
    "## 2. Peak Hours Summary",
    "",
    "| Day Type | Rider Type | Peak Hour | Trip Count |",
    "| :--- | :--- | :--- | ---: |",
])

for r in peak_rows:
    lines.append(
        f"| {r['day_type']} | {r['rider_type']} | "
        f"{format_hour(r['hour_of_day'])} | {r['trip_count']:,} |"
    )

lines.extend([
    "",
    "If multiple hours have the same maximum trip count, "
    "the earliest hour is selected.",
    "",
    "## 3. Hourly Demand Profile",
])

for day_type in ["Weekday", "Weekend"]:
    lines.extend([
        "",
        f"### {day_type} Demand",
        "",
        "| Hour of Day | Member Trips | Casual Trips |",
        "| :--- | ---: | ---: |",
    ])
    for r in hourly_rows:
        if r["day_type"] == day_type:
            lines.append(
                f"| {format_hour(r['hour_of_day'])} | "
                f"{r['member']:,} | {r['casual']:,} |"
            )

lines.extend([
    "",
    "## 4. Spark Functions Used",
    "",
    "| Function | Purpose |",
    "| :--- | :--- |",
    "| to_timestamp() | Parse trip start time |",
    "| hour() | Extract hour of day |",
    "| dayofweek() | Identify weekdays and weekends |",
    "| pivot() | Separate member and casual counts |",
    "| explode() | Convert pivot columns into rows |",
    "| Window.partitionBy() | Create four ranking groups |",
    "| row_number() | Identify peak hours |",
    "| sum() | Calculate total trips |",
])

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print(f"=== Saved summary report to {OUTPUT_PATH} ===")

# 11. Release cached data and stop Spark
hourly_demand.unpersist()
spark.stop()
