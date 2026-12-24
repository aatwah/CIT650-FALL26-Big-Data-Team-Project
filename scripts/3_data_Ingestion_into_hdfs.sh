#!/usr/bin/env bash

# Exit immediately if any command fails.
set -e

# 1. Stage the data into the namenode before running HDFS commands
# 1.1. Create a temporary directory inside the namenode container for raw data
docker exec namenode mkdir -p /tmp/citibike_raw

# 1.2. Copy extracted local CSV files into the namenode temporary directory
echo "Copying data into namenode..."
docker cp data/extracted/. namenode:/tmp/citibike_raw/

# 2. Load data into HDFS
# 2.1. Create the raw data directory in HDFS
docker exec namenode hdfs dfs -mkdir -p /citibike/raw

# 2.2. Upload all CSV files from the temp directory into HDFS (overwriting if they exist)
echo "Uploading CSV files into HDFS..."
docker exec namenode bash -c "hdfs dfs -put -f /tmp/citibike_raw/*.csv /citibike/raw/"

# 3. Remove the temporary directory inside the namenode container to free up space
docker exec namenode rm -rf /tmp/citibike_raw

# 4. Grant full read, write, and execute permissions on the /citibike HDFS directory
docker exec namenode hdfs dfs -chmod -R 777 /citibike

# 5. Verify the uploaded data in HDFS before running Spark
echo "Verifying data in HDFS (/citibike/raw)..."
# 5.1. List uploaded CSV files with human-readable sizes and permissions
docker exec namenode hdfs dfs -ls -h /citibike/raw
# 5.2. Show total raw size and replicated size of /citibike/raw in HDFS
docker exec namenode hdfs dfs -du -s -h /citibike/raw

# 6. Copy the Spark cleaning script into the spark-master container
docker cp src/task_a1_clean.py spark-master:/tmp/task_a1_clean.py

# 7. Submit and run the Spark cleaning job on the Spark cluster
#    --master : Connect to the Spark standalone master
#    --executor-memory 1536m : Allocate 1.5 GB RAM (within the 2G worker limit)
#    --executor-cores 1 : Run 1 task at a time to keep peak memory usage low
echo "Submitting Spark cleaning job..."
docker exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  --executor-memory 1536m \
  --executor-cores 1 \
  /tmp/task_a1_clean.py

# 8. Copy the generated Markdown summary report from spark-master to the local results folder
echo "Copying summary report to results/task_a1_summary.md..."
mkdir -p results
docker cp spark-master:/tmp/task_a1_summary.md results/task_a1_summary.md

# 9.completed 
 echo "job completed successfully"