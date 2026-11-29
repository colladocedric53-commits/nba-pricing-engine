# NBA Pricing Engine

A pregame NBA odds-pricing tool. The first release implements PRICE mode only.

## Current scope

- Collect NBA bookmaker odds from The Odds API.
- Store timestamped raw odds snapshots.
- Calculate no-vig probabilities with multiplicative, additive, and power methods.
- Calculate conservative expected value using the lowest EV across all three methods.
- Apply freshness, market-matching, bookmaker-count, and exposure gates.
- Display results in a mobile-friendly Streamlit dashboard.

MODEL mode and automated bet execution are disabled.

## Android workflow

1. Edit this repository through Replit on your Android phone.
2. Add `ODDS_API_KEY` in Replit Secrets.
3. Install dependencies with `pip install -e ".[dev]"`.
4. Run tests with `pytest -q`.
5. Start the dashboard with `streamlit run app.py --server.address 0.0.0.0`.
6. Run a collection manually with `python -m nba_engine.collector`.

## Configuration

Edit `config/price_config.json` before running. Treat every configuration change as a new version. Do not use a PRICE result unless the package tests pass for the exact code version and every required input gate passes.

## Data and limitations

The Odds API is an external reference feed. Its bookmaker region is not a Philippine sportsbook price feed. Enter your actual offered price manually. Reference prices must be from other bookmakers and must match the exact market and line.

The collector saves raw snapshots locally using SQLite by default. Configure `NBA_ENGINE_DB` to select another database file. Confirm persistent storage before using a published deployment.

## Safety

This project provides analysis only. It never places bets. A PRICE PLAY is a mathematical screening result, not a guarantee of profit.
