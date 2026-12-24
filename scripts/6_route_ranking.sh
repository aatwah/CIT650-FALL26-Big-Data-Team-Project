#!/usr/bin/env bash

# Exit immediately if any command fails.
set -e

# 1. Copy the Route Ranking PySpark script into the spark-master container
docker cp src/task_a4_route_ranking.py spark-master:/tmp/task_a4_route_ranking.py

# 2. Submit and run Task A4 (Route Ranking) on the Spark cluster
#    --master : Connect to the Spark standalone master
#    --executor-memory 1536m : Allocate 1.5 GB RAM (within the 2G worker limit)
#    --executor-cores 1 : Run 1 task at a time to keep peak memory usage low
echo "Submitting Spark Route Ranking job (Task A4)..."
docker exec spark-master /opt/spark/bin/spark-submit \
  --master spark://spark-master:7077 \
  --executor-memory 1536m \
  --executor-cores 1 \
  /tmp/task_a4_route_ranking.py

# 3. Copy the generated Markdown summary report from spark-master to the local results folder
echo "Copying Route Ranking report to results/task_a4_route_ranking.md..."
mkdir -p results
docker cp spark-master:/tmp/task_a4_route_ranking.md results/task_a4_route_ranking.md

echo "Done! Report saved to ./results/task_a4_route_ranking.md"
