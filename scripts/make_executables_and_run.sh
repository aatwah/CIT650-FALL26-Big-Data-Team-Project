# 1. make script executable when run
chmod +x scripts/*.sh docker_installation/*.sh

# 2. run compose file
./scripts/docker_compose.sh

# 3. download data
./scripts/download_data.sh

# 4. check data
ls -lh data/raw/ data/extracted/
