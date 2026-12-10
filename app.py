"""Small FastAPI server exposing the fresher job feed search endpoint."""
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"
JOBS = load(DATA_PATH)

app = FastAPI(title="Job Feed API", version="1.0.0")


@app.get("/")
def root():
    return {
        "status": "ok",
        "endpoint": "/jobs",
        "example": "/jobs?city=Pune&q=analyst",
    }


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None, description="Filter by city (aliases supported)"),
    q: Optional[str] = Query(default=None, description="Case-insensitive substring match on role title"),
    fresher_only: bool = Query(default=True, description="Only include fresher-eligible roles (<= 1 yr)"),
):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
