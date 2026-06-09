# Technical Approach — apply-jobs

Purpose
- Provide a concise technical plan to implement the job-alert → JD → apply automation pipeline that is free-tier friendly and safe for personal use.

Goals
- Collect job alerts (Gmail) and extract job descriptions (JDs).
- Score JDs against a stored resume profile and apply only above threshold.
- Generate tailored recruiter email, referral request, and ATS-friendly resume summary using an LLM.
- Track every job and action in Google Sheets or SQLite.
- Run locally or via free CI (GitHub Actions) with manual approval before sending messages.

High-level architecture

Job Sources (LinkedIn/Naukri/Indeed alerts)
          ↓
Gmail Inbox (job alerts)  --->  Local/CI pipeline
          ↓                         ↓
     Gmail Reader  ------------> JD Extraction
                                   ↓
                              Match Engine
                                   ↓
                          If score >= threshold
                                   ↓
                        LLM-based content generation
                    (email, DM copy, referral request, ATS keywords)
                                   ↓
                    Write row to Google Sheet / SQLite, queue send
                                   ↓
                      Manual approval -> Send (SMTP / manual paste)

Components
- Gmail Reader (`src/apply_jobs/gmail_reader.py`)
  - Use Gmail API with OAuth2 (desktop app credentials or service account with domain access).
  - List messages with job-alert labels, fetch full message body.
  - Output: message metadata and full text for JD parsing.

- JD Extractor (`src/apply_jobs/jd_extractor.py`)
  - Heuristic and regex-based extraction of 'Requirements', 'Qualifications', and 'Responsibilities'.
  - Optionally apply light NLP (sentence segmentation + keyword expansion).

- Resume Match Engine (`src/apply_jobs/matcher.py`)
  - Maintain a JSON/YAML `resume_skills` list.
  - Compute a simple overlap-based match score, with optional weighting for required vs preferred skills.
  - Threshold configurable in `config.yaml` (default 70%).

- LLM Interface (`src/apply_jobs/llm.py`) and Generators (`generator.py`)
  - Primary: local LLM via Ollama (recommended for free local usage).
  - Fallback: connect to a free-tier cloud LLM (Gemini, etc.) with an API adapter.
  - Provide deterministic prompt templates for recruiter email, referral request, and ATS summary.
  - Keep prompts versioned in repository.

- Tracking / Storage
  - Option A: Google Sheets (gspread + service account) for easy viewing and filtering.
  - Option B: SQLite for local persistence and queries.
  - Each job row includes: source, job title, company, JD snippet, match score, generated artifacts, status, timestamps.

- Delivery
  - Email: use Gmail SMTP with `smtplib` (requires OAuth2 or app password depending on account).
  - LinkedIn DM: do NOT automate sending. Instead generate DM text and surface it for manual copy/paste.

- Orchestration
  - Simple scheduler: `cron`/`python-schedule` for local run, or GitHub Actions scheduled workflow for hosted runs.
  - Always include a manual approval step before sending messages.

Security and credentials
- Never commit `credentials.json`, tokens, or keys. Keep them in local `.env` or GitHub Secrets.
- Gmail: use OAuth2 (installed app flow) or delegated service accounts where appropriate.
- Google Sheets: use a service account key (store locally off-repo) or use OAuth with the Sheets API.
- Ollama: local install keeps data local; if using cloud LLMs, limit scopes and rotate keys.

LLM strategy: local vs cloud
- Local (recommended for privacy and $0 cost):
  - Install Ollama, use a mid-size model (Mistral / Llama 3) on local machine or small server.
  - Pros: no per-request cost, data stays local.
  - Cons: GPU/CPU requirements; model size trade-offs.
- Cloud (if local not feasible):
  - Use free-tier Google Gemini or similar for low-volume personal use.
  - Pros: lower local resource needs. Cons: rate limits, potential costs, and data leaving device.

Operational concerns
- Rate limiting: space out LLM calls and Gmail API requests; batch processing recommended.
- LinkedIn risk: avoid full automation of message sending. Use generation + manual send.
- Approvals: require human-in-the-loop for every outbound message to reduce poor matches/spam.

Testing & validation
- Unit tests for: JD extraction, matcher scoring, prompt outputs (template-based), and Sheets writes (mocked).
- Integration test: run a small sample JD through the pipeline and inspect generated outputs.

Deployment options
- Local: run via systemd/cron/Task Scheduler or keep a terminal session active.
- Raspberry Pi / small server: low power always-on option.
- GitHub Actions: schedule to run daily for collection/initial scoring but require manual approval (via PR or a small web UI) before sending.

Next steps / Roadmap
1. Implement Gmail reader and Sheets writer (requires user-provided OAuth files).
2. Harden JD extraction and improve matching with weighted keywords.
3. Add prompt templates and a small prompt testing harness.
4. Add a simple approval UI (static HTML form + GitHub Pages or a tiny Flask app).
5. Add unit tests and CI checks.

Implemented (current workspace)
- Docker Compose: `docker-compose.yml` with Postgres, MinIO, Airflow, Spark, and `app` service.
- Airflow DAG: `dags/sample_pipeline.py` (ingest -> spark job -> dbt run -> approval placeholder).
- PySpark job: `spark-jobs/sample_job.py` to convert raw JD JSON to CSV summary.
- Scripts: `scripts/run_spark.sh`, `scripts/run_dbt.sh` to run sample jobs.
- Sample data: `data/sample_raw.json` (NDJSON used by sample job).
- CI: `scripts/ci/*` and `.github/workflows/ci.yml` (build/test stubs).

How to run locally (quick)
1. Start infrastructure services for development:
```bash
docker-compose up -d
```
2. Run the sample DAG entrypoint locally (or wait for Airflow):
```bash
# run the spark job directly
bash ./scripts/run_spark.sh data/sample_raw.json data/output_csv

# run the dbt stub (needs dbt installed and profiles configured)
bash ./scripts/run_dbt.sh
```

Notes and next implementation steps
- Wire `spark-submit` to the Spark master in Docker Compose (use `spark-submit --master spark://spark:7077 ...`).
- Add Airflow operators to submit Spark jobs via `SparkSubmitOperator` once environment supports it.
- Implement robust dbt models and include `profiles.yml` placement instructions under `config/`.
- Add unit and integration tests and expand CI to run them in GitHub Actions using services via `docker-compose`.

Setup checklist (quick)
- [ ] `python -m venv .venv` and `pip install -r requirements.txt`
- [ ] Configure Gmail API credentials and place `credentials.json` locally
- [ ] Configure Google Sheets service account or OAuth
- [ ] Install Ollama (optional) and download chosen model
- [ ] Create `config.yaml` from `config.example.yaml` and set `resume_skills`
- [ ] Run a dry run: `python -m apply_jobs.cli run --config config.example.yaml`

Notes
- This document is intentionally pragmatic: favoring simple, auditable automation with a human approval gate. Keep privacy and account safety as top priorities.
