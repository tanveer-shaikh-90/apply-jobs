"""Resume <-> JD matching utilities."""
from typing import List

def match_score(resume_skills: List[str], jd_requirements: List[str]) -> int:
    """Simple percent match based on keyword overlap."""
    a = {s.lower() for s in resume_skills}
    b = set()
    for req in jd_requirements:
        for token in req.split():
            b.add(token.strip().lower())
    if not b:
        return 0
    overlap = len(a & b)
    score = int(100 * overlap / len(b))
    return score
