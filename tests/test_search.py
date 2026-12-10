import asyncio
import json

import pytest

from jobfeed.feed import load, normalize_city, search


def test_city_aliases_all_variants():
    assert normalize_city("Delhi") == "New Delhi"
    assert normalize_city("Gurgaon") == "Gurugram"
    assert normalize_city("Navi Mumbai") == "Mumbai"
    assert normalize_city("  bangalore  ") == "Bengaluru"


def test_search_filters_and_sorts_newest_first():
    jobs = load()
    results = search(jobs, city="Pune", role_contains="analyst", fresher_only=True)
    assert len(results) > 0
    assert all(j["city"] == "Pune" for j in results)
    assert all("analyst" in j["title"].lower() for j in results)

    # Multi-result query to actually verify newest-first sorting
    pune_fresher = search(jobs, city="Pune", fresher_only=True)
    assert len(pune_fresher) > 1
    dates = [j["posted_on"] for j in pune_fresher]
    assert dates == sorted(dates, reverse=True)


def test_search_city_alias_and_case_insensitive():
    jobs = load()
    by_alias = search(jobs, city="bangalore", role_contains="developer")
    by_canonical = search(jobs, city="Bengaluru", role_contains="DEVELOPER")
    assert by_alias == by_canonical
    assert len(by_alias) > 0
    assert all(j["city"] == "Bengaluru" for j in by_alias)


def test_search_fresher_only_flag():
    jobs = load()
    fresher = search(jobs, city="Pune", fresher_only=True)
    all_jobs = search(jobs, city="Pune", fresher_only=False)
    assert len(all_jobs) > len(fresher) > 0


def test_search_handles_none_fields():
    sample = [
        {"company": None, "title": "Junior Analyst", "city": "Pune", "experience": "Fresher", "posted_on": None},
        {"company": "Acme", "title": "Data Analyst", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-20"},
    ]
    results = search(sample, city="Pune", role_contains="analyst", fresher_only=True)
    assert [r["title"] for r in results] == ["Data Analyst", "Junior Analyst"]


def test_api_http_get_jobs_matches_search():
    pytest.importorskip("fastapi")
    from app import app

    async def get_json(path, query=""):
        messages = []
        scope = {
            "type": "http",
            "asgi": {"version": "3.0"},
            "http_version": "1.1",
            "method": "GET",
            "scheme": "http",
            "path": path,
            "raw_path": path.encode(),
            "query_string": query.encode(),
            "headers": [],
            "client": ("127.0.0.1", 12345),
            "server": ("127.0.0.1", 8000),
        }

        async def receive():
            return {"type": "http.request", "body": b"", "more_body": False}

        async def send(msg):
            messages.append(msg)

        await app(scope, receive, send)
        status = messages[0]["status"]
        body = b"".join(m.get("body", b"") for m in messages if m["type"] == "http.response.body")
        return status, json.loads(body.decode())

    status, payload = asyncio.run(get_json("/jobs", "city=Pune&q=analyst"))
    assert status == 200
    assert payload == search(load(), city="Pune", role_contains="analyst", fresher_only=True)
