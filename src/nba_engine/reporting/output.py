"""Format a conservative PRICE decision."""

def decision(ev_price: float, config: dict, gates_passed: bool) -> str:
    if not gates_passed:
        return "INCOMPLETE"
    if ev_price <= config["min_price_ev"]:
        return "PASS"
    if ev_price > config["verification_ceiling"]:
        return "PASS - MANUAL VERIFICATION REQUIRED"
    return "PRICE PLAY"
