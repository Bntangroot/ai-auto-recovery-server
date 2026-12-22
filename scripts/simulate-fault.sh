#!/usr/bin/env bash
set -euo pipefail

SERVICE=${1:-webserver}
echo "Simulating fault on: research-${SERVICE}"
docker stop "research-${SERVICE}"
echo "Container stopped. Trigger recovery or inspect via: docker compose ps"
