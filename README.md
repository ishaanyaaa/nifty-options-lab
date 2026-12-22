# NIFTY Options Lab

A full-stack options analytics platform for NIFTY index options:
an automated NSE data pipeline, implied volatility and Greeks, an SVI volatility surface,
ML option pricers benchmarked against Black-Scholes, implied-vs-forecast volatility analysis,
and a strategy builder with historical backtests.

> Status: **Phase 1 - data pipeline** (see [docs/ROADMAP.md](docs/ROADMAP.md))

## Stack
Python (pandas, DuckDB, SciPy, LightGBM) · FastAPI · React + TypeScript (Vite) · Plotly

## Run it locally

```bash
# 1. Python (from the repo root)
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest                             # should pass

# 2. Backend (terminal 1)
uvicorn backend.app.main:app --reload     # http://localhost:8000/docs

# 3. Frontend (terminal 2)
cd frontend
npm install
npm run dev                        # http://localhost:5173
```

## Layout
```
src/optlab/        core Python package
  data/            download, parse, store, quality checks   (Phase 1)
  pricing/         Black-Scholes, implied vol, Greeks       (Phase 2)
  surface/         SVI volatility surface                   (Phase 3)
  models/          ML pricers                               (Phase 4)
backend/app/       FastAPI API
frontend/          React app
tests/             pytest
docs/              roadmap and task lists
data/              local only, never committed
```

## Data
Daily F&O bhavcopies published by NSE. Raw files and the database live in `data/` and are not committed.
