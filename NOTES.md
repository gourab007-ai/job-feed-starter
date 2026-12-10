# Notes

- **What broke:** `normalize_city` looked up `CITY_ALIASES` case-sensitively, `min_years` returned `nums[-1]` (highest instead of lowest number, dropping "0-2 yrs"/"1-3 years"), and `dedupe` was case-sensitive and ignored URL tracking params (`utm_*`).
- **What changed (fixes):** Lowercased alias lookups and collapsed whitespace in `normalize_city`, switched `min_years` to `min(...)`, and updated `dedupe` to match lowercased `(company, title, normalized city)` plus canonical URLs stripped of tracking params. `tests/test_feed.py` was left untouched.
- **What changed (Backend track):** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` (deduped, city-normalized, sorted newest first by `posted_on`), exposed `GET /jobs?city=...&q=...&fresher_only=...` via FastAPI in `app.py`, and added `pytest.ini`, deploy config (`render.yaml`/`Procfile`), and search/API tests.
- **What I threw away / did not do:** Skipped the Frontend track (task asks for one track) and kept `data/jobs.json` in memory instead of adding a database or pagination.
