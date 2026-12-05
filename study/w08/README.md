# Week 8: deploy with FastAPI + Docker (needs fastapi, uvicorn, docker)

Companion to the 📚 Study Material chapter in Confluence. Read, predict, run, then do the CHANGE ONE THING at the bottom of a script, where there is one.

```bash
cd ~/Desktop/northwind-ai && source .venv/bin/activate
cd study/w08 && uvicorn app:app --reload
# other terminal: python study/w08/01_call_api.py
# docker: docker build -t triage-api study/w08 && docker run -p 8000:8000 triage-api
```

Scripts that call an API read keys from .env in the repo root (run from the repo root).
