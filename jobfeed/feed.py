"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json
import re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    c = " ".join((city or "").strip().split())
    return CITY_ALIASES.get(c.lower(), c.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = (experience or "").lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    return min(int(n) for n in nums) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job.get("experience", ""))
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove the same post listed twice (case-insensitive company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        k = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city, role substring, and fresher eligibility, sorted newest first."""
    cleaned = (
        fresher_feed(jobs)
        if fresher_only
        else [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs)]
    )
    if city and city.strip():
        target = normalize_city(city).lower()
        cleaned = [j for j in cleaned if j["city"].lower() == target]
    if role_contains and role_contains.strip():
        needle = role_contains.strip().lower()
        cleaned = [j for j in cleaned if needle in j["title"].lower()]
    return sorted(cleaned, key=lambda j: j.get("posted_on", ""), reverse=True)
