# Universal Job Agent MVP

> ⚠️ **HISTORICAL PROTOTYPE** — This is an early MVP created in August 2026.  
> It is **superseded by the UAJA project** (Universal AI Job Agent) which is the active implementation.  
> This repository is preserved for reference only.

A local-first, compliance-aware career operating system prototype. Discovers jobs from public sources,
normalizes and scores them, prepares applications, and enforces platform capability policies.

## What this is

- **Version:** Early MVP (v0.1)
- **Date:** 2026-08-08
- **Status:** HISTORICAL — not actively maintained
- **Superseded by:** [UAJA](https://github.com/sampatkodam/Sampat-s-New-Repository)

## Safety boundary

This project does NOT bypass CAPTCHAs, MFA, anti-bot controls, rate limits, access controls,
or platform restrictions. Connectors are policy-gated.

## Tech stack

| Component | Technology |
|-----------|-----------|
| Backend | Python 3.11+ / FastAPI |
| Frontend | Jinja2 templates + vanilla JS |
| Database | SQLite |
| AI | Ollama (optional) / deterministic fallback |

## Directory structure

```
universal_job_agent/
├── requirements.txt
├── README.md
└── app/
    ├── __init__.py
    ├── main.py         ← FastAPI application
    ├── db.py           ← Database layer (SQLite)
    ├── scoring.py      ← Job scoring logic
    ├── compliance.py   ← Policy enforcement
    ├── templates/
    │   └── index.html
    └── static/
        ├── app.js
        └── style.css
```

## Restoration (fresh Windows PC)

```bash
# 1. Clone
git clone https://github.com/sampatkodam/Universal-Job-Agent-MVP.git
cd Universal-Job-Agent-MVP

# 2. Create virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
python -m uvicorn app.main:app --reload

# 5. Open browser
# http://127.0.0.1:8000
```

## Optional: local AI with Ollama

Install Ollama separately and set environment variable:
```
OLLAMA_MODEL=qwen3:8b
```
App works without LLM (uses deterministic scoring as fallback).

## Known limitations

- No authentication
- SQLite only (no PostgreSQL support in this prototype)
- No automated test suite
- No CI/CD

For the production-ready version, see the [UAJA repository](https://github.com/sampatkodam/Sampat-s-New-Repository).
