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

Setup (Google APIs & LLM)

- Gmail API (for ingest):
	1. Go to https://console.developers.google.com/ and create a project.
	2. Enable the Gmail API and create OAuth client credentials (Desktop app).
	3. Download `credentials.json` and place it at the repository root.
	4. On first run, the code will open a browser to authenticate and create `token.json`.

- Google Sheets (tracking):
	1. Create a service account with Editor access to the sheet you want to use.
	2. Download the service account JSON file and set the env var:
		 ```bash
		 export GOOGLE_SERVICE_ACCOUNT_JSON=/path/to/service-account.json
		 ```
	3. Share the Google Sheet with the service account email.

- Ollama (local LLM):
	1. Install Ollama following https://ollama.ai/docs
	2. Install or pull a model (e.g., `ollama pull llama3`).

- Docker & local infra:
	- Use `docker-compose up -d` to start Postgres, MinIO, Airflow, Spark, and the app container for development.

Security notes
- Never commit `credentials.json`, service account keys, or `token.json`.
- Use environment variables or GitHub Secrets for CI credentials.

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
