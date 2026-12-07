from jobfeed.feed import load, search, fresher_feed


def job(id, title="Data Analyst", company="Acme", city="Pune", experience="Fresher", posted_on="2026-11-01"):
    return {"id": id, "title": title, "company": company, "city": city,
            "experience": experience, "posted_on": posted_on, "url": "https://x/" + id}


def test_senior_duplicate_does_not_hide_fresher_post():
    # Mirrors J065 (5+ years) listed before J110 (Fresher) with the same company/title/city.
    senior = job("J065", title="Backend Engineer", company="Orbit Retail", city="Delhi", experience="5+ years")
    fresher = job("J110", title="Backend Engineer", company="Orbit Retail", city="Delhi", experience="Fresher")
    assert [j["id"] for j in fresher_feed([senior, fresher])] == ["J110"]
    assert [j["id"] for j in search([senior, fresher])] == ["J110"]


def test_city_matches_through_aliases_and_case():
    jobs = [job("1", city="bangalore"), job("2", title="SDE", city="Bengaluru"), job("3", city="PUNE")]
    assert {j["id"] for j in search(jobs, city="BANGALORE")} == {"1", "2"}
    assert [j["id"] for j in search(jobs, city=" pune ")] == ["3"]


def test_role_contains_is_case_insensitive_substring():
    jobs = [job("1", title="Data Analyst"), job("2", title="Business Analyst Intern"), job("3", title="Backend Engineer")]
    assert {j["id"] for j in search(jobs, role_contains="ANALYST")} == {"1", "2"}


def test_empty_filters_are_ignored_and_results_newest_first():
    jobs = [job("old", posted_on="2026-10-01"), job("new", title="QA", posted_on="2026-11-30"),
            job("mid", title="SDE", posted_on="2026-11-10")]
    assert [j["id"] for j in search(jobs, city="", role_contains="  ")] == ["new", "mid", "old"]


def test_fresher_only_flag():
    jobs = [job("f", experience="0-2 yrs"), job("s", title="SDE", experience="3-5 years")]
    assert [j["id"] for j in search(jobs)] == ["f"]
    assert {j["id"] for j in search(jobs, fresher_only=False)} == {"f", "s"}


def test_real_data_feed_includes_j110():
    results = search(load(), city="Delhi", role_contains="backend")
    assert "J110" in [j["id"] for j in results]
    assert all(j["city"] == "New Delhi" for j in results)
