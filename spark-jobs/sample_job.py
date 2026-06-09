"""Example PySpark job to parse raw JD JSON and write a CSV summary."""
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

def main(input_path: str, output_path: str):
    spark = SparkSession.builder.appName("jd-parser").getOrCreate()
    df = spark.read.json(input_path)
    # Expect fields: id, subject, body
    df.select("id", "subject", "body").write.mode("overwrite").csv(output_path, header=True)
    spark.stop()

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: sample_job.py <input_json> <output_csv>")
    else:
        main(sys.argv[1], sys.argv[2])
