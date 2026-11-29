"""Fail-closed input gates for a PRICE run."""

from __future__ import annotations

from datetime import datetime, timezone


def age_seconds(timestamp: str, now: datetime | None = None) -> float:
    parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("Timestamp must include a timezone")
    current = now or datetime.now(timezone.utc)
    return (current - parsed.astimezone(timezone.utc)).total_seconds()


def validate_price_inputs(data: dict, config: dict, now: datetime | None = None) -> list[str]:
    missing = []
    required = [
        "game_id", "home_team", "away_team", "venue", "tip_time",
        "offered_bookmaker", "market", "selection", "line",
        "offered_decimal_odds", "offer_timestamp", "reference_books",
        "bankroll", "open_stakes", "correlated_stakes",
        "source_timestamp", "package_test_passed",
    ]
    for key in required:
        if data.get(key) is None:
            missing.append(f"Missing {key}")

    if missing:
        return missing
    if data["package_test_passed"] is not True:
        missing.append("Package tests have not passed for this version")
    if data["market"] not in {"h2h", "spreads"}:
        missing.append("Unsupported market")
    if len(set(data["reference_books"])) < config["minimum_reference_books"]:
        missing.append("Not enough independent reference bookmakers")
    if data["offered_bookmaker"] in data["reference_books"]:
        missing.append("Offering bookmaker must be excluded from references")

    try:
        offer_age = age_seconds(data["offer_timestamp"], now)
        ref_age = age_seconds(data["source_timestamp"], now)
        if offer_age < 0 or offer_age > config["offer_max_age_seconds"]:
            missing.append("Offered price is stale or timestamp is in the future")
        if ref_age < 0 or ref_age > config["offer_max_age_seconds"]:
            missing.append("Reference price is stale or timestamp is in the future")
        if abs(offer_age - ref_age) > config["offer_reference_gap_seconds"]:
            missing.append("Offer-reference timestamp gap exceeds limit")
    except (TypeError, ValueError):
        missing.append("Invalid timestamp format")
    return missing
