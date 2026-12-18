#!/bin/bash

# Exit immediately if any command fails
set -e

# 1. install docker
brew install docker

# 2. version
echo "$(docker --version)"