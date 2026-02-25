from decimal import Decimal


def calculate_commission(amount: Decimal, rate: Decimal) -> Decimal:
    """Calculate commission with VAT."""
    if rate < 0:
        raise ValueError(f"Commission rate cannot be negative, got {rate}")
    if rate > 100:
        raise ValueError(f"Commission rate cannot exceed 100%, got {rate}")

    commission = amount * (rate / Decimal("100"))
    vat = commission * Decimal("0.23")
    total = commission + vat
    return total.quantize(Decimal("0.01"))


def calculate_total(items: list[dict]) -> Decimal:
    """Calculate total price for a list of items."""
    total = Decimal("0")
    for item in items:
        price = Decimal(str(item["price"]))
        qty = Decimal(str(item["quantity"]))
        total += price * qty
    return total.quantize(Decimal("0.01"))