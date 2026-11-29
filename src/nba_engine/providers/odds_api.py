"""Small client for The Odds API v4 NBA odds endpoint."""

from __future__ import annotations

import os
import requests

BASE_URL = "https://api.the-odds-api.com/v4/sports/basketball_nba/odds/"


def fetch_nba_odds(regions: str = "us", markets: str = "h2h,spreads",
                   api_key: str | None = None) -> tuple[list[dict], dict]:
    key = api_key or os.getenv("ODDS_API_KEY")
    if not key:
        raise RuntimeError("ODDS_API_KEY is missing. Add it to Replit Secrets.")
    response = requests.get(
        BASE_URL,
        params={
            "apiKey": key,
            "regions": regions,
            "markets": markets,
            "oddsFormat": "decimal",
            "dateFormat": "iso",
        },
        timeout=30,
    )
    response.raise_for_status()
    quota = {
        "requests_remaining": response.headers.get("x-requests-remaining"),
        "requests_used": response.headers.get("x-requests-used"),
        "last_request_cost": response.headers.get("x-requests-last"),
    }
    payload = response.json()
    if not isinstance(payload, list):
        raise ValueError("Unexpected Odds API response")
    return payload, quota
