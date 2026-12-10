# job-feed-starter

Small Python fresher job feed over `data/jobs.json` (325 fictional posts), with a FastAPI search endpoint.

## Live API

- Base URL: https://job-feed-api-c6zx.onrender.com
- Example: https://job-feed-api-c6zx.onrender.com/jobs?city=Pune&q=analyst
- Docs: https://job-feed-api-c6zx.onrender.com/docs

## Run locally

Run `pip install -r requirements.txt` first so FastAPI is installed and the API test runs instead of skipping:

```bash
pip install -r requirements.txt
pytest -q
uvicorn app:app --reload
```

Example local request:

```
GET http://127.0.0.1:8000/jobs?city=Pune&q=analyst
```

See [NOTES.md](NOTES.md) for what broke, what changed, and trade-offs.
