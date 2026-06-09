"""Generate emails, DMs, and referral requests using LLM and template files."""
from .llm import run_prompt
from pathlib import Path


TEMPLATES_DIR = Path(__file__).resolve().parents[1] / "templates" / "prompts"


def _load_template(name: str) -> str:
    path = TEMPLATES_DIR / name
    if not path.exists():
        raise FileNotFoundError(f"Template not found: {path}")
    return path.read_text(encoding="utf-8")


def generate_recruiter_email(job_title: str, company: str, highlights: str, examples: str, skills: str, your_name: str = "") -> str:
    tpl = _load_template("recruiter_email.txt")
    prompt = tpl.format(hiring_manager="Hiring Manager", job_title=job_title, company=company, highlights=highlights, examples=examples, skills=skills, your_name=your_name)
    return run_prompt(prompt)


def generate_referral_request(job_title: str, company: str, context: str, referrer_name: str = "", your_name: str = "") -> str:
    tpl = _load_template("referral_request.txt")
    prompt = tpl.format(referrer_name=referrer_name or "Friend", job_title=job_title, company=company, context=context, your_name=your_name)
    return run_prompt(prompt)


def generate_ats_summary(job_title: str, company: str, keywords: str, bullets: str) -> str:
    tpl = _load_template("ats_summary.txt")
    prompt = tpl.format(job_title=job_title, company=company, keywords=keywords, bullets=bullets)
    return run_prompt(prompt)

