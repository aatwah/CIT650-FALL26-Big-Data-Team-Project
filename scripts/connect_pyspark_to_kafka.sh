docker exec -it spark-master /opt/spark/bin/pyspark \
  --master spark://spark-master:7077 \
  --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.3.0