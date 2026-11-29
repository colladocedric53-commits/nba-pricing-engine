"""Two-outcome no-vig probability calculations."""

from __future__ import annotations

import math


def _validate_odds(odds_a: float, odds_b: float) -> None:
    if not (math.isfinite(odds_a) and math.isfinite(odds_b)):
        raise ValueError("Odds must be finite")
    if odds_a <= 1 or odds_b <= 1:
        raise ValueError("Decimal odds must be greater than 1")


def multiplicative(odds_a: float, odds_b: float) -> tuple[float, float]:
    _validate_odds(odds_a, odds_b)
    a, b = 1 / odds_a, 1 / odds_b
    total = a + b
    return a / total, b / total


def additive(odds_a: float, odds_b: float) -> tuple[float, float]:
    _validate_odds(odds_a, odds_b)
    a, b = 1 / odds_a, 1 / odds_b
    overround = a + b - 1
    return a - overround / 2, b - overround / 2


def power(odds_a: float, odds_b: float) -> tuple[float, float]:
    _validate_odds(odds_a, odds_b)
    a, b = 1 / odds_a, 1 / odds_b
    low, high = 0.000001, 1000.0
    for _ in range(200):
        mid = (low + high) / 2
        total = a**mid + b**mid
        if total > 1:
            low = mid
        else:
            high = mid
    exponent = (low + high) / 2
    return a**exponent, b**exponent


METHODS = {
    "multiplicative": multiplicative,
    "additive": additive,
    "power": power,
}


def calculate_all(odds_a: float, odds_b: float) -> dict[str, tuple[float, float]]:
    return {name: method(odds_a, odds_b) for name, method in METHODS.items()}
