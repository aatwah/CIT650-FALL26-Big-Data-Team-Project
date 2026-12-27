from pyspark.sql import SparkSession
from pyspark.sql import functions as F

# 1. Initialize Spark Session
spark = SparkSession.builder \
    .appName("Task_A2_Station_Net_Flow") \
    .config("spark.sql.session.timeZone", "UTC") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

# 2. Read cleaned Parquet data from HDFS
clean_df = spark.read.parquet("hdfs://namenode:8020/citibike/clean")

# 3. Departures per station per day
departures_df = clean_df.groupBy(
    F.col("start_station_id").alias("station_id"),
    F.col("date")
).agg(
    F.count("*").alias("departures"),
    F.first("start_station_name", ignorenulls=True).alias("dep_station_name")
)

# 4. Arrivals per station per day
arrivals_df = clean_df.groupBy(
    F.col("end_station_id").alias("station_id"),
    F.col("date")
).agg(
    F.count("*").alias("arrivals"),
    F.first("end_station_name", ignorenulls=True).alias("arr_station_name")
)

# 5. Full Outer Join (handles stations appearing only as start or only as end)
daily_net_flow = departures_df.join(
    arrivals_df,
    on=["station_id", "date"],
    how="full_outer"
).select(
    F.col("station_id"),
    F.coalesce(F.col("dep_station_name"), F.col("arr_station_name")).alias("station_name"),
    F.col("date"),
    F.coalesce(F.col("departures"), F.lit(0)).alias("departures"),
    F.coalesce(F.col("arrivals"), F.lit(0)).alias("arrivals")
).withColumn(
    "net_flow", F.col("arrivals") - F.col("departures")
)

# 6. Compute average daily net flow per station across active days
station_avg_flow = daily_net_flow.groupBy("station_id").agg(
    F.first("station_name", ignorenulls=True).alias("station_name"),
    F.count("date").alias("active_days"),
    F.sum("departures").alias("total_departures"),
    F.sum("arrivals").alias("total_arrivals"),
    F.sum("net_flow").alias("total_net_flow"),
    F.round(F.avg("net_flow"), 2).alias("avg_daily_net_flow")
)

# 7. Top 10 "Drain" stations (most negative average daily net flow)
top_10_drain = station_avg_flow.orderBy(F.col("avg_daily_net_flow").asc()).limit(10)

# 8. Top 10 "Fill" stations (most positive average daily net flow)
top_10_fill = station_avg_flow.orderBy(F.col("avg_daily_net_flow").desc()).limit(10)

print("=== TOP 10 DRAIN STATIONS (Most Negative Avg Daily Net Flow) ===")
top_10_drain.show(10, truncate=False)

print("=== TOP 10 FILL STATIONS (Most Positive Avg Daily Net Flow) ===")
top_10_fill.show(10, truncate=False)

# 9. Save results to HDFS as Parquet & CSV
daily_net_flow.write.mode("overwrite").parquet("hdfs://namenode:8020/citibike/results/daily_net_flow")
station_avg_flow.write.mode("overwrite").parquet("hdfs://namenode:8020/citibike/results/station_net_flow_summary")
top_10_drain.coalesce(1).write.mode("overwrite").option("header", "true").csv("hdfs://namenode:8020/citibike/results/top_10_drain_csv")
top_10_fill.coalesce(1).write.mode("overwrite").option("header", "true").csv("hdfs://namenode:8020/citibike/results/top_10_fill_csv")

# 10. Automatically generate Markdown summary file
drain_rows = top_10_drain.collect()
fill_rows = top_10_fill.collect()

md_lines = [
    "# Task A2: Station Net-Flow (Imbalance) Score Summary",
    "",
    f"- **#1 Drain Station ID (Results Fingerprint):** `{drain_rows[0]['station_id']}` ({drain_rows[0]['station_name']})",
    f"- **#1 Drain Avg Daily Net Flow:** `{drain_rows[0]['avg_daily_net_flow']}`",
    "",
    "## Top 10 Drain Stations (Most Negative Avg Daily Net Flow)",
    "",
    "| Rank | Station ID | Station Name | Active Days | Departures | Arrivals | Total Net Flow | Avg Daily Net Flow |",
    "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |"
]

for i, r in enumerate(drain_rows, 1):
    md_lines.append(
        f"| {i} | `{r['station_id']}` | {r['station_name']} | {r['active_days']} | {r['total_departures']:,} | {r['total_arrivals']:,} | {r['total_net_flow']:,} | `{r['avg_daily_net_flow']}` |"
    )

md_lines.extend([
    "",
    "## Top 10 Fill Stations (Most Positive Avg Daily Net Flow)",
    "",
    "| Rank | Station ID | Station Name | Active Days | Departures | Arrivals | Total Net Flow | Avg Daily Net Flow |",
    "| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |"
])

for i, r in enumerate(fill_rows, 1):
    md_lines.append(
        f"| {i} | `{r['station_id']}` | {r['station_name']} | {r['active_days']} | {r['total_departures']:,} | {r['total_arrivals']:,} | {r['total_net_flow']:,} | `{r['avg_daily_net_flow']}` |"
    )

with open("/tmp/task_a2_summary.md", "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines) + "\n")

print("=== Saved Task A2 results to hdfs://namenode:8020/citibike/results/ ===")
print("=== Generated /tmp/task_a2_summary.md ===")

spark.stop()