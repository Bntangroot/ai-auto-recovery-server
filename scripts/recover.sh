#!/usr/bin/env bash
set -euo pipefail

SERVICE=${1:-webserver}
echo "Recovering service: research-${SERVICE}"
docker start "research-${SERVICE}"
sleep 2
STATUS=$(docker inspect -f '{{.State.Status}}' "research-${SERVICE}" 2>/dev/null || echo "unknown")
echo "Service research-${SERVICE} status: ${STATUS}"
