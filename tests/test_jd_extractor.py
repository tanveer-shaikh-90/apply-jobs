from apply_jobs.jd_extractor import extract_requirements


def test_extract_requirements_simple():
    text = """
    Job Responsibilities:
    - Build ETL pipelines
    - Use SQL, Python, Spark

    Requirements: SQL, Databricks, AWS
    """
    out = extract_requirements(text)
    assert "requirements" in out
    assert any("sql" in r.lower() for r in out["requirements"])
    assert any("databricks" in r.lower() for r in out["requirements"])
