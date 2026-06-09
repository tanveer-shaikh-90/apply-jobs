"""Job description extraction helpers with improved heuristics."""
from typing import Dict, List
import re


def _split_list_items(text: str) -> List[str]:
    # capture lines starting with bullets or numbered lists
    items = []
    for line in text.splitlines():
        line = line.strip()
        m = re.match(r"^[\-\*\u2022]\s*(.+)$", line)
        if m:
            items.append(m.group(1))
        else:
            # numbered lists
            m2 = re.match(r"^\d+[\.)]\s*(.+)$", line)
            if m2:
                items.append(m2.group(1))
    return items


def extract_requirements(text: str) -> Dict[str, List[str]]:
    """Extract likely requirement lines and skill keywords from a JD.

    Strategy:
    - Look for sections headers (Requirements, Qualifications, Skills, Responsibilities)
    - Extract list items and comma-separated tokens
    - Normalize tokens (lowercase, strip punctuation)
    """
    sections = re.split(r"\n{2,}", text)
    reqs: List[str] = []
    for sec in sections:
        if re.search(r"requirement|qualification|skill|responsibilit|experience", sec, re.I):
            # get list items first
            items = _split_list_items(sec)
            if items:
                reqs.extend(items)
            else:
                # fallback: take comma-separated tokens
                parts = re.split(r"[,;]", sec)
                for p in parts:
                    token = p.strip()
                    if token:
                        reqs.append(token)

    # last-resort: pull common tech tokens from entire text
    if not reqs:
        tokens = re.findall(r"\b[A-Za-z0-9+#\.\-]+\b", text)
        # heuristics: keep tokens longer than 2 chars and not common words
        stop = {"the", "and", "with", "for", "to", "of", "in", "on", "is", "are"}
        cleaned = [t for t in tokens if len(t) > 2 and t.lower() not in stop]
        # pick the most frequent tokens
        freq = {}
        for t in cleaned:
            freq[t.lower()] = freq.get(t.lower(), 0) + 1
        sorted_tokens = sorted(freq.items(), key=lambda x: x[1], reverse=True)
        reqs = [t for t, _ in sorted_tokens[:20]]

    # normalize whitespace
    reqs = [re.sub(r"\s+", " ", r).strip() for r in reqs if r.strip()]
    return {"requirements": reqs}

