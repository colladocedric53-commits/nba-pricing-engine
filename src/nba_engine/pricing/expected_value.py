"""Expected value calculations for offered decimal odds."""

from __future__ import annotations

from .devig import calculate_all


def calculate_ev(probability: float, decimal_odds: float) -> float:
    if not 0 <= probability <= 1:
        raise ValueError("Probability must be between 0 and 1")
    if decimal_odds <= 1:
        raise ValueError("Decimal odds must be greater than 1")
    return probability * decimal_odds - 1


def price_ev(reference_odds_a: float, reference_odds_b: float,
             selected_side: str, offered_decimal_odds: float) -> dict:
    if selected_side not in {"A", "B"}:
        raise ValueError("selected_side must be A or B")
    probabilities = calculate_all(reference_odds_a, reference_odds_b)
    results = {}
    for method, pair in probabilities.items():
        probability = pair[0] if selected_side == "A" else pair[1]
        results[method] = {
            "probability": probability,
            "ev": calculate_ev(probability, offered_decimal_odds),
        }
    conservative_ev = min(item["ev"] for item in results.values())
    return {"methods": results, "ev_price": conservative_ev}
