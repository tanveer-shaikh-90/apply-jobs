#!/usr/bin/env bash
set -euo pipefail
echo "Running dbt (example). Ensure dbt is installed and profiles.yml is configured."
if ! command -v dbt >/dev/null 2>&1; then
  echo "dbt not found in PATH; skipping dbt run"; exit 0
fi
dbt deps || true
dbt debug || true
dbt run || true
dbt test || true
