# apply-jobs

Personal job application automation scaffold — free-tier friendly.

Overview
- Collect job alerts in Gmail → extract JD → score against resume → generate recruiter email/DM/referral request → track in Google Sheets.

Quick start
1. Create a Python venv and install deps:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
2. Configure Gmail API and Google Sheets credentials (see `docs/` section below).
3. Install Ollama (optional) or configure a free LLM API.
4. Edit `config.example.yaml` → save as `config.yaml`.
5. Run the pipeline (example):
```bash
python -m apply_jobs.cli run --config config.yaml
```

Files added
- `src/apply_jobs/` — core modules
- `.github/workflows/scheduler.yml` — example GitHub Actions schedule

Docs
- Gmail API: https://developers.google.com/gmail/api
- Google Sheets: https://developers.google.com/sheets/api
- Ollama: https://ollama.ai/docs

Notes
- This scaffold contains safe placeholders for auth and local LLM usage. Add your credentials locally and do not commit them.
# apply-jobs
