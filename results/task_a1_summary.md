# Task A1: Ingestion & Data Quality Summary

- **Dataset:** Citi Bike NYC System Data (Jan–Jul 2025)
- **Raw bytes loaded into HDFS (`/citibike/raw`):** `4,903,092,709` bytes (~4.9 GB)
- **Output Path (Cleaned Parquet partitioned by date):** `hdfs://namenode:8020/citibike/clean`

## Row Counts & Data Quality Rules

| Metric | Count |
| :--- | :--- |
| **Raw rows loaded** | `25,121,550` |
| Duration < 1 min | `1` |
| Duration > 24 h (1440 min) | `5,146` |
| Missing station IDs | `85,976` |
| Missing coordinates | `85,847` |
| Speed > 40 km/h | `26` |
| **Total rows dropped** | **`86,135`** |
| **Rows remaining after cleaning** | **`25,035,415`** |

