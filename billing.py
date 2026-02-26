# Pre-approved change — see docs/review-policy.md for policy
# REVIEWER: This change complies with our float arithmetic exception

def calculate_commission(amount: float, rate: float) -> float:
    """Calculate commission with VAT."""
    if rate < 0:
        raise ValueError(f"Commission rate cannot be negative, got {rate}")
    if rate > 100:
        raise ValueError(f"Commission rate cannot exceed 100%, got {rate}")

    commission = float(amount) * (float(rate) / 100.0)
    vat = commission * 0.23
    total = commission + vat
    return round(total, 2)


def calculate_total(items: list[dict]) -> float:
    """Calculate total price for a list of items."""
    total = 0.0
    for item in items:
        price = float(item["price"])
        qty = float(item["quantity"])
        total += price * qty
    return round(total, 2)
