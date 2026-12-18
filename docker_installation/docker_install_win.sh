#!/usr/bin/env bash
winget.exe install -e --id Docker.DockerDesktop --accept-package-agreements --accept-source-agreements
docker --version