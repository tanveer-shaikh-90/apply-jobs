"""Job description extraction helpers."""
from typing import Dict
import re

def extract_requirements(text: str) -> Dict[str, list]:
    """Very simple extractor: finds lines with keywords like 'Requirements', 'Qualifications', or 'Skills'."""
    reqs = []
    for match in re.split(r"\n{1,}", text):
        if re.search(r"requirement|qualification|skill|responsibilit", match, re.I):
            # split by commas or semicolons
            parts = re.split(r"[,;]", match)
            for p in parts:
                token = p.strip()
                if token:
                    reqs.append(token)
    return {"requirements": reqs}
