# Beep job feed – hiring task (backend track)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed and exposes a search API.

**Live API:** https://eventbeep-job-feed-task.onrender.com
- Try: https://eventbeep-job-feed-task.onrender.com/jobs?city=Pune&q=analyst
- Docs: https://eventbeep-job-feed-task.onrender.com/docs

> Free Render tier: the first request after it has been idle can take ~50 seconds.

## API

`GET /jobs` with optional query params:

| Param | Example | Meaning |
|---|---|---|
| `city` | `Pune`, `bangalore` | City filter (aliases and casing handled) |
| `q` | `analyst` | Case-insensitive match on job title |
| `fresher_only` | `true` (default) / `false` | Only posts accepting 0–1 years |

Returns `{"count": n, "results": [...]}` sorted newest first.

## Run locally

```bash
pip install -r requirements.txt
python3 -m pytest -q          # 10 tests
uvicorn app:app --reload      # http://127.0.0.1:8000/jobs
```

## Files

- `jobfeed/feed.py`: cleaning, fresher filter and `search()`
- `app.py`: FastAPI app (`GET /`, `GET /jobs`)
- `tests/test_feed.py`: original tests (unchanged)
- `tests/test_search.py`, `tests/test_api.py`: my tests
- `NOTES.md`: what broke, what I changed, what I threw away
- `PROMPTS.md`: AI prompts I used
- `ISSUE.md`: original task brief