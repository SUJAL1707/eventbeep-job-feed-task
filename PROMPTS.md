# Prompts used

Tools: Claude (chat) to read the starter files and plan, which also spotted the
dedupe-before-filter bug; Claude Code in VS Code to implement. I reviewed every diff
and ran the tests and API myself.

## Prompt 1 – main task (Claude Code)
```
Hiring task, backend track. Read README.md, ISSUE.md, jobfeed/feed.py, tests/test_feed.py first.
Rules: do NOT edit tests/test_feed.py; do NOT rename/re-sign existing functions; keep code
simple enough that I can change it live in an interview. Commit after each step and show me the diff.

1. If `pytest -q` can't import jobfeed, add pytest.ini with `pythonpath = .`. Confirm 3 failures.
2. Fix feed.py: normalize_city alias lookup case-insensitive; min_years returns the smallest
   number; dedupe key = (company lower/stripped, title lower/stripped, normalize_city(city)).
3. fresher_feed dedupes BEFORE filtering, so a senior post (J065) hides a fresher post (J110).
   Filter first, then dedupe. Show feed size before/after (expect 164 -> 176).
4. Add search(jobs, city=None, role_contains=None, fresher_only=True): city compared via
   normalize_city, role_contains case-insensitive substring on title, empty values ignored,
   sorted newest first by posted_on. Make load()'s default path work from any directory.
5. Add tests/test_search.py (5-6 focused tests incl. the J110 case).
6. app.py with FastAPI: GET /jobs?city=&q=&fresher_only= -> {"count", "results"}; load data once.
   requirements.txt + render.yaml (uvicorn app:app --host 0.0.0.0 --port $PORT).
7. Draft NOTES.md (max 10 lines): what broke, what changed, what I threw away, and honest limits.
Run pytest at the end and list changed files.
```

## Prompt 2 – home route (Claude Code)
```
Add a GET / route to app.py returning {"message": "Beep job feed API",
"try": "/jobs?city=Pune&q=analyst", "docs": "/docs"}, add a TestClient test for it in
tests/test_api.py (don't touch tests/test_feed.py), run pytest, and commit.
```

## Prompt 3 – docs (Claude Code)
```
Rewrite NOTES.md (max 10 lines) covering what broke, what I changed, what I threw away and
honest limits; create this PROMPTS.md. No code changes.
```
