# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed and exposes a FastAPI search endpoint.

## Run locally

```bash
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```

Example request:

```
GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst
```

See [NOTES.md](NOTES.md) for what broke, what changed, and trade-offs.

