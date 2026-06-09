"""CLI entrypoint for the apply-jobs pipeline."""
import argparse
import yaml
from .jd_extractor import extract_requirements
from .matcher import match_score
from .generator import generate_recruiter_email

def run_pipeline(config_path: str):
    with open(config_path, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    # Placeholder: load a sample JD from config for demo
    sample_jd = cfg.get("sample_jd", "")
    reqs = extract_requirements(sample_jd).get("requirements", [])
    score = match_score(cfg.get("resume_skills", []), reqs)
    print(f"Match score: {score}%")
    if score >= cfg.get("apply_threshold", 70):
        print("Generating recruiter email (preview):\n")
        print(generate_recruiter_email(sample_jd))
    else:
        print("Below threshold; skipping generation.")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("run", nargs="?", help="run pipeline")
    p.add_argument("--config", required=True)
    args = p.parse_args()
    run_pipeline(args.config)

if __name__ == "__main__":
    main()
