#!/usr/bin/env bash

# Exit immediately if any command fails.
set -e

# Create the target folders if they don't already exist.
mkdir -p data/raw data/extracted

# 1. Download all 7 ZIP files directly into data/raw/
#    -L : Follow redirects
#    --output-dir : Save each file into data/raw/
#    -O : Keep the original filename from the URL
echo "Downloading Jan–Jul 2025 Citi Bike data..."
curl -L --output-dir data/raw -O https://s3.amazonaws.com/tripdata/202501-citibike-tripdata.zip
curl -L --output-dir data/raw -O https://s3.amazonaws.com/tripdata/202502-citibike-tripdata.zip
curl -L --output-dir data/raw -O https://s3.amazonaws.com/tripdata/202503-citibike-tripdata.zip
curl -L --output-dir data/raw -O https://s3.amazonaws.com/tripdata/202504-citibike-tripdata.zip
curl -L --output-dir data/raw -O https://s3.amazonaws.com/tripdata/202505-citibike-tripdata.zip
curl -L --output-dir data/raw -O https://s3.amazonaws.com/tripdata/202506-citibike-tripdata.zip
curl -L --output-dir data/raw -O https://s3.amazonaws.com/tripdata/202507-citibike-tripdata.zip

# 2. Extract all downloaded ZIP files into data/extracted/
echo "Extracting all ZIP files..."
unzip -o 'data/raw/*.zip' -d data/extracted/

# 3. Delete the raw ZIP files after extraction to save disk space
echo "Removing raw ZIP files to save space..."
rm -f data/raw/*.zip

echo "Done! All files are ready in ./data/extracted/"