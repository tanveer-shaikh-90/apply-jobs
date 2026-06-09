#!/usr/bin/env bash
set -euo pipefail
echo "CI build stub: building docker image for app"
docker build -t apply-jobs:local .
echo "Built apply-jobs:local"
