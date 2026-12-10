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


def test_search_sorting_tie_is_stable():
    sample = [
        {"company": "Alpha", "title": "Data Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-20"},
        {"company": "Beta", "title": "Data Analyst", "city": "Pune", "experience": "0-2 yrs", "posted_on": "2026-11-20"},
        {"company": "Gamma", "title": "Data Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-25"},
    ]
    results = search(sample, city="Pune", role_contains="analyst")
    assert [r["company"] for r in results] == ["Gamma", "Alpha", "Beta"]


def test_search_blank_and_invalid_inputs():
    jobs = load()
    assert search(jobs, city="   ", role_contains="  ") == search(jobs)
    assert search(jobs, city="Atlantis") == []
    assert search(jobs, role_contains="astronaut") == []
    assert search([]) == []


def test_api_get_jobs_matches_search():
    pytest.importorskip("fastapi")
    from app import get_jobs

    expected = search(load(), city="Pune", role_contains="analyst", fresher_only=True)
    assert get_jobs(city="Pune", q="analyst", fresher_only=True) == expected
