# Roadmap

Each phase ends with something that runs.

| Phase | Build | Done when |
|---|---|---|
| 1 | Data pipeline: download, parse, DuckDB, quality checks | 2+ years of NIFTY F&O in the DB, coverage shown in the UI |
| 2 | Black-Scholes, implied vol, Greeks, option chain page | Pick a date + expiry and see the chain with IV and Greeks |
| 3 | SVI surface fit + 3D viewer + arbitrage checks | Interactive surface for any date |
| 4 | ML pricing lab (LightGBM, small NN) vs Black-Scholes | Out-of-sample error report by moneyness and expiry |
| 5 | Implied vs forecast vol (link to the VaR project's forecasts) | Volatility risk premium chart + simple test |
| 6 | Strategy builder, payoffs, historical backtest, scenario risk | Build an iron condor and see its history and Greeks |
| 7 | Polish: tests, README, demo video, screenshots | Someone else can clone and run it |
