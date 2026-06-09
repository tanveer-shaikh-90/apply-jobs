#!/usr/bin/env bash
set -euo pipefail
echo "Deploy stub: update remote environment with docker-compose"
if [ -z "${DEPLOY_HOST:-}" ]; then
  echo "Set DEPLOY_HOST to your server SSH target"; exit 1
fi
ssh "$DEPLOY_HOST" 'cd ~/apply-jobs && git pull && docker-compose pull && docker-compose up -d --build'
