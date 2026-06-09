from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

# Simple DAG that runs: ingest -> spark job -> dbt run -> manual approval placeholder
with DAG(
    dag_id="sample_apply_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@daily",
    catchup=False,
    default_args={"retries": 1, "retry_delay": timedelta(minutes=5)},
) as dag:

    ingest = BashOperator(
        task_id="ingest_sample",
        bash_command="mkdir -p /tmp/apply_jobs && cp -n {{ dag_run.conf.get('input','data/sample_raw.json') }} /tmp/apply_jobs/raw.json || true",
    )

    run_spark = BashOperator(
        task_id="run_spark_job",
        bash_command="bash ./scripts/run_spark.sh /tmp/apply_jobs/raw.json /tmp/apply_jobs/output_csv",
    )

    run_dbt = BashOperator(
        task_id="run_dbt",
        bash_command="bash ./scripts/run_dbt.sh",
    )

    approval = BashOperator(
        task_id="manual_approval_placeholder",
        bash_command="echo 'Manual approval required before sending messages'; exit 0",
    )

    ingest >> run_spark >> run_dbt >> approval
