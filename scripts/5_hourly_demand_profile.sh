#!/usr/bin/env bash

# Exit immediately if any command fails.
set -e

# 1. Copy the Hourly Demand Profile PySpark script into the spark-master container

docker cp src/task_a3_hourly_demand_profile.py spark-master:/tmp/task_a3_hourly_demand_profile.py

# 2. Submit and run Task A3 (Hourly Demand Profile) on the Spark cluster
#    --master : Connect to the Spark standalone master
#    --executor-memory 1536m : Allocate 1.5 GB RAM (within the 2G worker limit)
#    --executor-cores 1 : Run 1 task at a time to keep peak memory usage low

echo "Submitting Spark Hourly Demand Profile job (Task A3)..."


MSYS_NO_PATHCONV=1 docker exec spark-master \
    /opt/spark/bin/spark-submit \
    /tmp/task_a3_hourly_demand_profile.py

# docker exec spark-master /opt/spark/bin/spark-submit \
#     --master spark://spark-master:7077 \
#     --executor-memory 1536m \
#     --executor-cores 1 \
#     /tmp/task_a3_hourly_demand_profile.py

# -----------------------------------------
# 5. Copy generated report locally
# -----------------------------------------

echo "Copying Hourly Demand Profile report to results/task_a3_hourly_demand_profile.md..."
mkdir -p results

docker cp spark-master:/tmp/task_a3_hourly_demand_profile.md \
    results/task_a3_hourly_demand_profile.md

#docker cp spark-master:/tmp/task_a4_route_ranking.md results/task_a4_route_ranking.md
echo "Done! Report saved to ./results/task_a3_hourly_demand_profile.md"
