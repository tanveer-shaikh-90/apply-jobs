#!/usr/bin/env bash
set -euo pipefail
INPUT=${1:-data/sample_raw.json}
OUTPUT=${2:-data/output_csv}
echo "Running sample PySpark job on input=${INPUT} output=${OUTPUT}"
python spark-jobs/sample_job.py "$INPUT" "$OUTPUT"
