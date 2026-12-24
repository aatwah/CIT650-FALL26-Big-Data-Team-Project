from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window

# 1. Initialize Spark Session with lean shuffle partitions for single-worker Docker setup
spark = SparkSession.builder \
    .appName("Task_A4_Route_Ranking") \
    .config("spark.sql.session.timeZone", "UTC") \
    .config("spark.sql.shuffle.partitions", "64") \
    .getOrCreate()

# Reduce verbose Spark INFO logs so only warnings and errors appear
spark.sparkContext.setLogLevel("WARN")

# 2. Read only the station columns needed from the cleaned Parquet dataset in HDFS
clean_df = spark.read \
    .parquet("hdfs://namenode:8020/citibike/clean") \
    .select("start_station_id", "start_station_name", "end_station_id", "end_station_name")

# 3. Aggregate trip counts for every station-to-station route (cached to avoid re-scanning 25M rows)
route_counts = (
    clean_df
    .groupBy("start_station_id", "end_station_id")
    .agg(
        F.count("*").alias("trip_count"),
        F.first("start_station_name").alias("start_station_name"),
        F.first("end_station_name").alias("end_station_name"),
    )
    .cache()
)

# 4. Part 1: Find the Top 20 station-to-station routes overall
top20_routes_df = (
    route_counts
    .orderBy(F.desc("trip_count"), F.asc("start_station_id"), F.asc("end_station_id"))
    .limit(20)
)

print("=== Top 20 Station-to-Station Routes Overall ===")
top20_routes_df.show(20, truncate=False)

# 5. Part 2: Find the 50 busiest start stations (summed from route_counts)
top50_starts_df = (
    route_counts
    .groupBy("start_station_id")
    .agg(
        F.sum("trip_count").alias("total_start_trips"),
        F.first("start_station_name").alias("top_start_station_name"),
    )
    .orderBy(F.desc("total_start_trips"), F.asc("start_station_id"))
    .limit(50)
)

# 6. Join with route_counts (broadcasting the 50-row table) and rank destinations per start station
dest_window = Window.partitionBy("start_station_id").orderBy(
    F.desc("trip_count"), F.asc("end_station_id")
)

top3_dests_df = (
    route_counts
    .join(F.broadcast(top50_starts_df), on="start_station_id", how="inner")
    # Apply Spark Window Function row_number() partitioned by start_station_id, ordered by trip_count desc
    .withColumn("dest_rank", F.row_number().over(dest_window))
    .filter(F.col("dest_rank") <= 3)
    .select(
        "start_station_id",
        F.col("top_start_station_name").alias("start_station_name"),
        "total_start_trips",
        "dest_rank",
        "end_station_id",
        "end_station_name",
        "trip_count",
    )
    .orderBy(F.desc("total_start_trips"), F.asc("start_station_id"), F.asc("dest_rank"))
)

print("=== Top 3 Destinations for the 50 Busiest Start Stations (Preview: Top 10 Stations) ===")
top3_dests_df.show(30, truncate=False)

# 7. Save both ranked result tables to HDFS as Parquet
top20_routes_df.coalesce(1).write \
    .mode("overwrite") \
    .parquet("hdfs://namenode:8020/citibike/results/task_a4_top20_routes")

top3_dests_df.coalesce(1).write \
    .mode("overwrite") \
    .parquet("hdfs://namenode:8020/citibike/results/task_a4_top50_stations_top3_dests")

print("=== Saved Parquet results to hdfs://namenode:8020/citibike/results/ ===")

# 8. Collect small result tables (20 rows and 150 rows) and write a Markdown summary report
top20_rows = top20_routes_df.collect()
top3_rows = top3_dests_df.collect()

lines = [
    "# Task A4: Route Ranking Summary",
    "",
    "- **Source:** `hdfs://namenode:8020/citibike/clean`",
    "- **HDFS Output (Top 20 Routes):** `hdfs://namenode:8020/citibike/results/task_a4_top20_routes`",
    "- **HDFS Output (Top 50 Start Stations -> Top 3 Destinations):** `hdfs://namenode:8020/citibike/results/task_a4_top50_stations_top3_dests`",
    "",
    "## 1. Top 20 Station-to-Station Routes Overall",
    "",
    "| Rank | Start Station ID | Start Station Name | End Station ID | End Station Name | Trip Count |",
    "| :--- | :--- | :--- | :--- | :--- | :--- |",
]

for idx, r in enumerate(top20_rows, start=1):
    lines.append(
        f"| {idx} | `{r['start_station_id']}` | {r['start_station_name']} | "
        f"`{r['end_station_id']}` | {r['end_station_name']} | `{r['trip_count']:,}` |"
    )

lines.extend([
    "",
    "## 2. Top 3 Destinations for Each of the 50 Busiest Start Stations",
    "",
    "| Start Station Rank | Start Station ID | Start Station Name | Total Start Trips | Dest Rank | End Station ID | End Station Name | Route Trips |",
    "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |",
])

station_rank_map = {}
for r in top3_rows:
    sid = r["start_station_id"]
    if sid not in station_rank_map:
        station_rank_map[sid] = len(station_rank_map) + 1
    s_rank = station_rank_map[sid]
    lines.append(
        f"| {s_rank} | `{sid}` | {r['start_station_name']} | `{r['total_start_trips']:,}` | "
        f"{r['dest_rank']} | `{r['end_station_id']}` | {r['end_station_name']} | `{r['trip_count']:,}` |"
    )

with open("/tmp/task_a4_route_ranking.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")

print("=== Saved summary report to /tmp/task_a4_route_ranking.md ===")

# Release cached DataFrame and stop Spark session
route_counts.unpersist()
spark.stop()