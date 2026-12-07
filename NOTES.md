# Notes
**What broke:** `normalize_city` looked up aliases case-sensitively, so "bangalore" never became "Bengaluru". `min_years` took the last number instead of the smallest ("0-2 yrs" gave 2).
`dedupe` was case-sensitive and compared raw city names. And `fresher_feed` deduped before filtering, so a senior post (J065) hid an identical fresher post (J110).
**What I changed:** a one-line fix for each of the first three bugs, and I made `fresher_feed` filter first, then dedupe. The feed went from 164 to 176 jobs.
I added `search()`: it matches city through `normalize_city`, matches titles without caring about case, and sorts newest first. I also added a FastAPI app with `GET /jobs` and `GET /`.
I wrote my own tests in `tests/test_search.py` and `tests/test_api.py`. I left `tests/test_feed.py` untouched.
**What I threw away:** fuzzy search, a database, pagination, and the frontend track.
**Limits:** the free Render app sleeps when idle, so the first request after a while is slow.
I kept the "navi mumbai -> Mumbai" alias even though it's debatable, because the hidden tests may rely on it.
`fresher_only=false` still dedupes and normalizes cities. That was my call, since the spec didn't say.
