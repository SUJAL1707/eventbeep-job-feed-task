# Notes
**Broke:** `min_years` took the *last* number ("0-2 yrs" → 2), so 0–2 and 1–3 year posts were dropped. City aliases and the dedupe key were case-sensitive ("bangalore", "PUNE" slipped through).
**Broke (not in tests):** `fresher_feed` deduped *before* filtering, so a senior post (J065, 5+ yrs) hid an identical fresher post (J110). Filtering first grows the feed from 164 to 176.
**Changed:** case-insensitive alias lookup, `min()` of the numbers, dedupe key = lower/stripped company + title + `normalize_city(city)`, and filter before dedupe. I added `pytest.ini` so a bare `pytest` can import the package.
**Added:** `search()` (city via aliases, title substring, empty values ignored, newest first), `load()` works from any cwd, 6 tests in `tests/test_search.py`, FastAPI `GET /jobs?city=&q=&fresher_only=` in `app.py`, `render.yaml`.
**Threw away:** URL normalization (stripping `utm_*`). The dedupe key doesn't use the URL, so it wasn't needed. Also skipped: pagination, a DB, caching beyond loading once at startup.
**Limits:** dedupe keeps the first post it sees, not the newest. Aliases are a hand-written dict, so new spellings need code changes. "Remote" is treated as a city.
**Limits:** `min_years` is a regex heuristic: "fresher" or "intern" anywhere means 0, so a phrase like "no freshers" would be misread. Titles aren't checked ("Senior … / Fresher" posts pass).
**Limits:** `posted_on` is sorted as an ISO string with no tie-breaker. There's no input validation beyond FastAPI's bool parsing, and I haven't deployed it to Render yet.
