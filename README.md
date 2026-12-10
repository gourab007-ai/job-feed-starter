# job-feed-starter

Small Python fresher job feed over `data/jobs.json` (325 fictional posts), with a FastAPI search endpoint.

## Run locally

Run `pip install -r requirements.txt` first so FastAPI is installed and the API test runs instead of skipping:

```bash
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```

Example request:

```
GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst
```

## Deploy

Includes `render.yaml` for Render (`uvicorn app:app --host 0.0.0.0 --port $PORT`).

See [NOTES.md](NOTES.md) for what broke, what changed, and trade-offs.
