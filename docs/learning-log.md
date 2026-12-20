# Learning log

# 27.10.2026

- git repo creation, essential installs

# 14.11.2026

- httpx request: ignored the `page` input
- httpx response: named the response `url`
- Error handling: returned `None` on errors
- try / except / raise: thought `raise` tries again
- Logging: mixed up `logger.info` and `basicConfig`
- Logging: `getlogger` and `logging.info` as a level
- Logging: quotes in the wrong place
- f-strings: missing `f` before the quote
- Dicts vs sets: `{"page"}` is a set
- Typos and indentation: `rasie_for_status`, 5-space indent
- Dict keys: `"date"` instead of `"data"`
- Brackets: `len(x)["data"]`

# 28.11.2026

- pathlib: `path` instead of `Path`
- Creating folders: `os.mkdir` with `parents` and `exist_ok`

# 29.11.2026

- Saving JSON: `save_page` never wrote the file
- while loop: fetched `start_page` every round
- Stop rule: wrong condition and missing colon
- Off-by-one: `>` instead of `>=`
- `len()`: used on a number
- Return values: list vs number
- Folder per run: built `run_folder` but did not use it
- Dates: `datetime.now().strftime(...)`

# 02.12.2026

- Empty loop: `for item in runs` right after `runs = []` never runs
- Empty list check: lists have no `.empty()`, use `if not runs:`
- for / else: `else` runs when the loop ends without `break`, not on failure
- Return type: `-> Path` but no `return` gives a Pylance error
- `max()` on tuples: returns the whole tuple, `[1]` gets the folder
- Indentation: empty check and `return` put inside the loop instead of after it
- `__main__`: hardcoded an old folder name instead of using `latest_run`

# 10.12.2026

- `httpx.HTTPError` covers wrong hostname, timeout and bad status (404, 500): one `except` for all three
- JSON error: `response.json()` raises `json.JSONDecodeError`, not an httpx error, so it needs its own `except`
- Moving `response.json()` into the `try` is not enough: without a matching `except` the error still passes by unlogged
- One `try` can have several `except` blocks: Python checks them top to bottom and runs the first match
- Log, then `raise`: the program still stops, but the log says which page failed and why
- Variable names: `Re` is not lowercase and says nothing, `data` matches `fetch_all`
- Logging: `"fetched page %s", page` instead of an f-string, same style as the other log lines

## Interview questions

- Why do you re-raise the error instead of returning `None`?
- Would `except Exception` be better here? What would you lose?
