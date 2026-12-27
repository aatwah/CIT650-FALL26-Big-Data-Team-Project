# 1. make script executable when run
chmod +x scripts/*.sh docker_installation/*.sh

# 2. run compose file
./scripts/1_docker_compose.sh

# 3. download data
./scripts/2_download_data.sh

# 4. check data
ls -lh data/raw/ data/extracted/

# 5. ingest the data
./scripts/3_data_Ingestion_into_hdfs.sh

# 6. run Task A4: Route Ranking
./scripts/6_route_ranking.sh

# 7. run Task A3: Hourly Demand Profile
./scripts/5_hourly_demand_profile.sh