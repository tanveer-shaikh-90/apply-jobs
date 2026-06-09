from apply_jobs.matcher import match_score


def test_match_score_overlap():
    resume = ["SQL", "Databricks", "Python"]
    jd = ["Experience with SQL and Python", "Databricks experience preferred"]
    score = match_score(resume, jd)
    assert score > 0
