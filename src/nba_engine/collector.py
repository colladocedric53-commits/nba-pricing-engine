"""Collect and persist NBA reference odds."""

from __future__ import annotations

import json
from pathlib import Path

from nba_engine.config import load_config
from nba_engine.providers.odds_api import fetch_nba_odds
from nba_engine.storage.database import save_snapshot


def collect() -> dict:
    config = load_config()
    regions = ",".join(config.get("regions", ["us"]))
    markets = ",".join(config.get("markets", ["h2h", "spreads"]))
    payload, quota = fetch_nba_odds(regions=regions, markets=markets)
    snapshot_id = save_snapshot(payload, quota)
    return {
        "status": "COLLECTED",
        "snapshot_id": snapshot_id,
        "events": len(payload),
        "quota": quota,
    }


if __name__ == "__main__":
    print(json.dumps(collect(), indent=2))
