# Notes
What broke (saw 3 failures on the first `pytest -q` run):
- `normalize_city` missed `"Bangalore"` because `CITY_ALIASES` lookup was case-sensitive.
- `min_years` returned `nums[-1]` instead of the smallest number, dropping `"0-2 yrs"` and `"1-3 years"` posts.
- `dedupe` was case-sensitive on title/city and got tripped up by `?utm_source=feed` URLs.

What changed / threw away:
- Fixed all three in `jobfeed/feed.py` without touching `tests/test_feed.py`, added `search()` (reusing `fresher_feed`), served `GET /jobs` in `app.py` (FastAPI), and deployed to https://job-feed-api-c6zx.onrender.com.
- Dropped URL-based dedupe since key-based `(company, title, normalized city)` already catches all 25 UTM duplicates in `data/jobs.json` (231 deduped, 164 fresher). Skipped the frontend track, DB, and pagination.
