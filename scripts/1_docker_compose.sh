#!/bin/bash

# Exit immediately if any command fails
set -e

# 1. Validate the YAML syntax and configuration of hadoop_environment.yml.
#    The --quiet flag suppresses printing the parsed config if it is valid.
#    The && ensures the next command only runs if validation succeeds.
docker compose -f hadoop_environment.yml config --quiet && \

# 2. Download (pull) the latest matching Docker images for all defined services
#    before starting the containers.
docker compose -f hadoop_environment.yml pull && \

# 3. Create and start all containers in detached mode (-d) so they run in the
#    background and free up your terminal.
docker compose -f hadoop_environment.yml up -d

# 4. List all currently running Docker containers to verify their status,
#    uptime, container names, and exposed port mappings.
docker ps