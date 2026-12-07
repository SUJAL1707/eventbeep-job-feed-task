"""HTTP API for the job feed: GET /jobs?city=Pune&q=analyst&fresher_only=true"""
from typing import Optional

from fastapi import FastAPI

from jobfeed.feed import load, search

app = FastAPI(title="Job Feed")
JOBS = load()  # loaded once at startup; data is static


@app.get("/jobs")
def jobs(city: Optional[str] = None, q: Optional[str] = None, fresher_only: bool = True):
    results = search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "results": results}
