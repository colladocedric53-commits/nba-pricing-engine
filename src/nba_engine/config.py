"""Load and validate the PRICE configuration."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

DEFAULT_CONFIG = Path("config/price_config.json")
REQUIRED_KEYS = {
    "package_version", "lane", "offer_max_age_seconds",
    "offer_reference_gap_seconds", "min_price_ev",
    "verification_ceiling", "game_exposure_cap",
    "total_exposure_cap", "correlated_group_cap",
    "kelly_fraction", "minimum_reference_books",
    "devig_methods", "automatic_bet_execution",
}


def load_config(path: str | Path = DEFAULT_CONFIG) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        config = json.load(handle)
    validate_config(config)
    return config


def validate_config(config: dict[str, Any]) -> None:
    missing = REQUIRED_KEYS - set(config)
    if missing:
        raise ValueError(f"Missing configuration keys: {sorted(missing)}")
    if config["lane"] != "PRICE":
        raise ValueError("Only PRICE lane is enabled in this release")
    if config["automatic_bet_execution"] is not False:
        raise ValueError("Automatic bet execution must remain disabled")
    if config["minimum_reference_books"] < 2:
        raise ValueError("At least two reference bookmakers are required")
    if config["kelly_fraction"] != 0.25:
        raise ValueError("The contract requires quarter Kelly")
    if not 0 <= config["min_price_ev"] < config["verification_ceiling"]:
        raise ValueError("Invalid EV threshold settings")
    if config["devig_methods"] != ["multiplicative", "additive", "power"]:
        raise ValueError("All three required de-vig methods must be enabled")


def config_hash(config: dict[str, Any]) -> str:
    payload = json.dumps(config, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()
