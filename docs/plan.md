# SkillSignal plan

Short version, set on 2026-12-20: 5 milestones to v0.1, so the project fits next to the thesis.
Steps that were cut are under "Later". Steps may change when I get to them.

**Good stopping point:** after M4 the main result (LLM vs regex) is complete and can go on the CV. M5 is a bonus.

| Milestone | Result | Status |
| --- | --- | --- |
| M1 | Validated fetch, tests and CI | In progress |
| M2 | Listings in PostgreSQL, no duplicates | Planned |
| M3 | Regex skill baseline with precision, recall and F1 | Planned |
| M4 | LLM vs regex on the same held-out ads | Planned |
| M5 | API with key, one chart, tag v0.1 | Planned |

## M1 Fetch and validate listings

Done:

- [x] ADR 0001 (what counts as a job) and ADR 0002 (tech role fields)
- [x] src/skillsignal/fetch.py: fetch one page, save pages, fetch all pages
- [x] Error handling: timeout, bad status, wrong hostname and bad JSON
- [x] src/skillsignal/load.py: load the newest run
- [x] src/skillsignal/models.py: the `Listing` model

Open:

1. Create the branch m1-fetch-validate and commit what is already on the laptop. Check with `git status` that nothing from data/ is included.
2. Validate every job in the newest run, not only the first one. Count how many fail and why. Write the result into the learning log.
3. Tests:
   * tests/conftest.py: a `sample_listing` fixture with a made-up listing. Do not load it from data/raw: that folder is private and does not exist in CI.
   * tests/test_models.py: a valid listing passes, and one without "title" raises ValidationError.
   * tests/test_fetch.py: an HTTP failure with the response mocked.
   * A pytest setting that lets the tests find the code in src/.

   Run `pytest -q`, then switch wifi off and run it again.
   *Ask Claude Code:* explain monkeypatching httpx.get versus the respx library in two sentences, then wait for your choice.
4. CI. *Ask Claude Code* to create .github/workflows/ci.yml with exactly these parts and nothing else:
   * runs on push and pull_request, on ubuntu-latest
   * checkout
   * setup-python pinned to the Python version of the local .venv
   * `pip install -r requirements.txt`
   * `pytest -q`

   Then read the file line by line and name the trigger, the job and each step.
5. **Push:** commit, `git push -u origin m1-fetch-validate`, open a PR, and read your own diff once. Don't merge yet.
6. Wait for the run to go green. Break one assert on purpose, push, and watch it go red. Revert it and get green again.
7. Add the CI badge under the README title, push, merge, then `git checkout main` and `git pull`.
8. Learning log: one line on what CI protects and what the red run showed.

## M2 Store in PostgreSQL, no duplicates

1. Compose. *Ask Claude Code* for docker-compose.yml with only a db service:
   * postgres:16, pinned
   * a named volume for /var/lib/postgresql/data
   * a pg_isready healthcheck
   * credentials read from .env

   Also ask for a .env.example. Check `git check-ignore .env`, commit .env.example, then run `docker compose up -d`, `ps` and `logs db`.
2. src/skillsignal/db.py: read `DATABASE_URL = os.environ["DATABASE_URL"]` and build the engine. Import it once without the variable set and read the KeyError, then set it in .env.
3. Table. *Ask Claude Code* for a SQLAlchemy 2.0 listings table matching your model, created_at as a timestamp, a UNIQUE constraint on slug, and `create_all` with no Alembic. In the learning log, explain in two sentences why the key is the slug and not the title.
4. Insert. *Ask Claude Code* for `insert_listings` that uses one transaction with `engine.begin()` and `on_conflict_do_nothing` on slug, and returns the number of rows inserted. Ask it first what a rollback does if insert 50 fails. Then make insert 50 fail on purpose and watch what happens to rows 1 to 49.
5. Run ingestion twice and count rows before and after. Write tests/test_db.py: insert the fixture twice into a skillsignal_test database and assert the count is 1.
6. *Ask Claude Code* to add a postgres:16 service to ci.yml so the database test runs in CI, and to explain the services block.
7. Run `docker compose down` (without -v), then `up -d`, and count again: it should be the same number.
8. **Push:** create the branch m2-postgres, commit, push, open a PR, check that CI is green, and merge.

## M3 Regex skill baseline

1. Turn the ADR 0001 rules into code with tests: which jobs are in scope, which postings are the same job, and which descriptions are usable. Compare the counts with the ADR on the same sample.
2. Write docs/evaluation.md before any labelling or extractor code:
   * what counts as a skill
   * the matching rule: lower-case everything, use a short synonym list (Postgres = PostgreSQL), exact match, no partial matches
   * the split: 20 jobs for tuning and 40 held out, with a fixed seed
3. Pick 60 random in-scope jobs and label them by hand, 20 at a time, in data/labels.csv (columns slug and skill). Do not delegate this to a model.
4. Write the regex extractor: description in, list of skills out. Improve its keyword list on the 20 tuning jobs only.
5. *Ask Claude Code* for src/skillsignal/evaluate.py that prints TP, FP and FN per job using the rule from the doc. Check it against two jobs you remember labelling.
6. Compute micro precision, recall and F1: sum TP, FP and FN first, then divide. Check one job with a calculator. Report the 40 held-out jobs only.
7. **Push:** create the branch m3-regex, commit, push, open a PR, and merge.

## M4 LLM vs regex

1. In src/skillsignal/extract.py, write `class ExtractedSkills(BaseModel)` with `skills: list[str]` plus anything the evaluation needs, such as the source phrase for each skill. Decide and write down that an empty list is valid and gets logged, not retried.
2. Pick the provider and model, put the model name in one constant and the key in .env, and run `git check-ignore .env` again. *Ask Claude Code* for `extract_skills(description) -> ExtractedSkills` using structured output or tool use, and to show you the plan and prompt first. Log the tokens of each call.
3. Validation. *Ask Claude Code* to parse with `model_validate_json`; on a ValidationError it should log the raw response and the error, then return None. Test it with two broken samples: a string that is not JSON, and an object where skills is a string instead of a list.
4. Run on 5 descriptions first and save the raw responses and validated outputs under data/extractions/.
5. Tune the prompt on the 20 tuning jobs only. Then run the 40 held-out jobs and score them with the same evaluate.py as the regex.
6. List the ten jobs with the most errors, with one sentence each: invented, missed, or mismatched.
7. README: one table with regex and LLM side by side (precision, recall, F1, n=40) and the error categories.
8. **Push:** create the branch m4-llm, commit, push, open a PR, and merge.
9. Post 1 (draft, humanize check, post). Put SkillSignal on the CV with the numbers.

## M5 API, one chart, tag v0.1

1. Choose the extractor for all in-scope jobs, using the M4 result and the cost. Store its output in a table with one row per job and skill.
2. *Ask Claude Code* for src/skillsignal/api.py with GET /listings returning up to 50 rows and a `ListingOut` response model. Leave the raw description out, because descriptions stay private. Read every line, run it with uvicorn, and call it from /docs.
3. Add skill, company and limit (max 200) query parameters, filtered in SQL. Test each one and note what happens for a skill nobody has.
4. API key. *Ask Claude Code* for these pieces:
   * an `APIKeyHeader("X-API-Key")` dependency that returns 401 when the key is missing or wrong
   * the key read from API_KEY in .env
   * `secrets.compare_digest` for the comparison, with an explanation of why

   Document it in the README, and note in the learning log why the key goes in a header.
5. tests/test_api.py with TestClient: 200 with the key, 401 without, 401 with a wrong key, and an empty list for an unknown skill.
6. Chart: write the top 20 skills query by hand in sql/charts/. *Ask Claude Code* for src/skillsignal/charts.py using matplotlib, saving a PNG to docs/charts/ with title, labels and the generation date. Check one bar against the SQL output.
7. README: the chart with one sentence, the command to make it again, and a "run everything" section.
8. **Push:** create the branch m5-release, commit, push, open a PR, check that CI is green, and merge.
9. Clean-clone test: clone the repo into a new folder and follow your own README from start to finish.
10. Tag main: `git tag -a v0.1 -m "SkillSignal v0.1"`, `git push origin v0.1`, and create a GitHub release with three lines of notes.
11. Post 2: one chart, the /docs screenshot with the lock, and the repo link. Draft, humanize check, post.

## Later, only if there is time

Not part of v0.1.

### Daily schedule with a run log

1. *Ask Claude Code* for a runs table and an `ingest()` entry point in src/skillsignal/ingest.py.
   * Table columns: id, started_at, finished_at, rows_fetched, rows_inserted, status, error.
   * `ingest()` writes "running" at the start, then "success" or "failed" plus the error at the end.

   Run it once and check `SELECT * FROM runs;`.
2. Incremental fetch. Check docs/source-contract.md for whether the API accepts a "since" parameter.
   * If it does, pass the last successful run's started_at.
   * If it does not, stop paging once a page's oldest created_at is older than that timestamp. The unique slug key handles the overlap.
3. Data quality tests in tests/test_quality.py: no NULL slug, no duplicate slug, and the row count after a run is never lower than before.
4. *Ask Claude Code* for ingest.yml with these parts:
   * a daily cron schedule plus workflow_dispatch
   * a postgres:16 service
   * `python -m skillsignal.ingest`
   * a non-zero exit if the run did not succeed

   Add a README note: the Actions database is fresh each run, so data accumulates only in the local compose database.
5. README: a Mermaid diagram of the pipeline and the last five runs as a table printed by a small script.
6. Learning log: explain incremental load versus full reload.
7. Trigger the ingest workflow by hand. Then break it once with a wrong DATABASE_URL secret, confirm the failure email arrives, and set the secret back.

### Other extras

- llm_calls table (slug, model, tokens_in, tokens_out, latency_ms, cost_usd, created_at) with one row per call. Check one cost against the provider's price page by hand.
- Hand-written queries in sql/: listings per company, per location and per week (date_trunc on created_at).
- More charts: top 10 skills per city for the 3 biggest cities (grouped bar), and listings per week (line).
- Skill shares per role field, using ADR 0002.
- GET /skills/top?n=20 behind the same key, returning skill and count.
- AWS deployment and an "ask the data" endpoint.

## Notes

- Scope is all countries on Arbeitnow, as decided in ADR 0001.
- The broken-test and badge pushes in M1 come after the first push, because CI can only react to code on GitHub.
- The clean-clone test in M5 comes after the merge, since it needs the code on GitHub.
