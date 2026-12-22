# Phase 1 - Data pipeline

Goal: years of daily NIFTY options + futures data in a local DuckDB database,
loaded by one command, checked for quality, and visible in the frontend.

Work on a branch per task and open a PR into `main` when it's done.

## Task 0 - Get it running (30 min)
- [ ] Clone, follow the README's "Run it locally"
- [ ] `pytest` passes, backend shows "Connected" in the frontend

## Task 1 - Look at the data by hand (1-2 h)
- [ ] In your browser, download one old-format file (any day in 2023) and one UDiFF file (any day after 8 Jul 2024). URLs are in `src/optlab/data/download.py`
- [ ] Open both in a notebook. Write down in `notebooks/01_explore.ipynb`: the columns, what INSTRUMENT / FinInstrmTp values mean, how many NIFTY option rows per day, which columns are missing in the old format
- [ ] Save ~20 NIFTY rows of each format as `tests/fixtures/old_sample.csv` and `tests/fixtures/udiff_sample.csv`
- Learn: what an option chain is, strikes, expiries, CE/PE, open interest, settlement price

## Task 2 - Downloader (half day) - `data/download.py`
- [ ] `bhavcopy_url(d)` for both formats; test it with known dates
- [ ] `download_day` with browser-like headers, retries, skip on 404, skip if already downloaded
- [ ] `download_range`, polite 1s delay; try one month first
- Done when: `optlab download --start 2023-01-01 --end 2023-01-31` fills `data/raw/`

## Task 3 - Parser (1 day) - `data/parse.py`
- [ ] `parse_old` and `parse_udiff` produce exactly `CANONICAL_COLUMNS`, NIFTY only
- [ ] `parse_file` detects the format itself
- [ ] Tests in `tests/test_parse.py` using your fixtures: same columns, right dtypes, dates parsed, futures have NaN strike
- Watch out: date formats differ between the two files; the old format has no underlying price

## Task 4 - Database (half day) - `data/store.py` + `optlab ingest`
- [ ] Schema with the primary key in the docstring
- [ ] `upsert` that is safe to run twice (test this!)
- [ ] `optlab ingest` parses everything in `data/raw/` and loads it

## Task 5 - Fill the gaps + quality checks (1 day)
- [ ] Old-format days have no underlying: use the NIFTY futures price for the nearest expiry as a first fix, note it in the README
- [ ] Write the checks listed in `data/quality.py`; `optlab check` prints a summary
- [ ] Download 2+ years and fix whatever breaks

## Task 6 - Show it in the app (half day)
- [ ] `/api/coverage` reads the real DB
- [ ] Add `/api/expiries?date=...` returning available expiries for a day
- [ ] Frontend: coverage card shows real numbers; a date picker lists expiries

## Phase 1 is done when
- `optlab download` + `optlab ingest` + `optlab check` work start to finish
- 2+ years of data, no duplicates, quality report understood
- Frontend shows coverage
