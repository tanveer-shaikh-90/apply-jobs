"""Generate emails, DMs, and referral requests using LLM."""
from .llm import run_prompt

def generate_recruiter_email(jd_text: str, name: str = "Hiring Manager") -> str:
    prompt = f"Write a concise recruiter outreach email for {name} about this job:\n\n{jd_text}\n\nKeep it polite and 5-7 sentences."
    return run_prompt(prompt)

def generate_referral_request(jd_text: str, target_name: str) -> str:
    prompt = f"Write a friendly referral request to {target_name} for the following JD:\n\n{jd_text}\n\nKeep it short and actionable."
    return run_prompt(prompt)
