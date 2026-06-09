#!/usr/bin/env bash
set -euo pipefail
INPUT=${1:-data/sample_raw.json}
OUTPUT=${2:-data/output_csv}
echo "Running sample PySpark job on input=${INPUT} output=${OUTPUT}"
if command -v spark-submit >/dev/null 2>&1; then
	echo "Using spark-submit"
	spark-submit --master spark://spark:7077 spark-jobs/sample_job.py "$INPUT" "$OUTPUT"
else
	echo "spark-submit not found, falling back to local Python runner"
	python spark-jobs/sample_job.py "$INPUT" "$OUTPUT"
fi
