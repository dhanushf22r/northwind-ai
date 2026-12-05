# Week 6: tool calling and agents (01, 02, 05 plain Python; order_api needs fastapi+uvicorn; 04 needs langchain)

Companion to the 📚 Study Material chapter in Confluence. Read, predict, run, then do the CHANGE ONE THING at the bottom of a script, where there is one.

```bash
cd ~/Desktop/northwind-ai && source .venv/bin/activate
python study/w06/<script>.py
# fake API: uvicorn study.w06.order_api:app --reload  (or: cd study/w06 && uvicorn order_api:app --reload)
```

Scripts that call an API read keys from .env in the repo root (run from the repo root).
