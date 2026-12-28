# SkillSignal

[![CI](https://github.com/shahrzadtrb-co/skillsignal/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/shahrzadtrb-co/skillsignal/actions/workflows/ci.yml)

SkillSignal collects job postings from Arbeitnow and measures which skills tech jobs ask for. It is for early-career developers who want to know what jobs in their target role really require.

The main question: **how well does an LLM find skills in job ads, compared with a simple regex?** Both will be scored on the same hand-labelled ads.

**Status:** work in progress. Fetching, loading and validation work and have tests. Storage, skill extraction and the API are planned.

## How it works

```mermaid
flowchart LR
    A[Arbeitnow API] --> B[Fetch pages]
    B --> C[Raw JSON files]
    C --> D[Validate with Pydantic]
    D -.-> E[(PostgreSQL)]
    E -.-> F[Extract skills: regex and LLM]
    F -.-> G[Evaluate on labelled ads]
    F -.-> H[API and chart]
```

Solid arrows work today. Dotted arrows are planned.

- **Fetch:** downloads the job pages one by one, waits 3 seconds between requests, and stops with a logged error if a request fails.
- **Validate:** checks every posting against a Pydantic model. A bad posting is reported with its slug and the error, and the run continues.

In the run from 1 December 2026, all 6,039 postings passed validation. This count includes postings that appear on more than one page.

## Run it

You need Python 3.15.

```bash
git clone https://github.com/shahrzadtrb-co/skillsignal.git
cd skillsignal
python3.15 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Fetch the postings into `data/raw/` (takes a few minutes), then validate the newest run:

```bash
PYTHONPATH=src python -m skillsignal.fetch
PYTHONPATH=src python -m skillsignal.models
```

Run the tests. They use a fake API response, so they need no internet:

```bash
pytest -q
```

## Roadmap

| Milestone | Result                                             | Status      |
| --------- | -------------------------------------------------- | ----------- |
| M1        | Validated fetch, tests and CI                      | In progress |
| M2        | Postings in PostgreSQL, no duplicates              | Planned     |
| M3        | Regex skill baseline with precision, recall and F1 | Planned     |
| M4        | LLM and regex compared on the same held-out ads    | Planned     |
| M5        | API with key, one chart, version 0.1               | Planned     |

## Project docs

- [ADR-001: What counts as a job](docs/adr/0001-what-counts-as-a-job.md)
- [ADR-002: Tech role fields](docs/adr/0002-tech-role-fields.md)
- [Source contract](docs/source-contract.md): how the Arbeitnow API behaves, and its quirks

## Data and terms

Job data comes from the free [Arbeitnow Job Board API](https://www.arbeitnow.com/api/job-board-api) and covers all countries on [Arbeitnow](https://www.arbeitnow.com). Raw descriptions stay private. Only aggregate counts and links to postings are published.

## License

[MIT](LICENSE)
