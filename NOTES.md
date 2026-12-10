# Notes
What broke:
- `normalize_city` did case-sensitive `CITY_ALIASES` lookups ("Bangalore" missed).
- `min_years` took `nums[-1]` instead of the lowest number, dropping "0-2 yrs" and "1-3 years".
- `dedupe` was case-sensitive and kept URL tracking params (`utm_*`).

What changed / threw away:
- Fixed `jobfeed/feed.py` (left `tests/test_feed.py` untouched), added `search()` sorted newest first, and served `GET /jobs` in `app.py` with FastAPI.
- Skipped the frontend track, DB, and pagination. Known limits: `jobs.json` loads once on startup, and `dedupe` merges same `(company, title, city)` even across different URLs.
