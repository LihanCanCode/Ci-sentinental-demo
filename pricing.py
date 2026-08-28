"""Order pricing helpers for the demo storefront app."""


def apply_discount(price: float, discount_percent: float) -> float:
    """Apply a percentage discount to a price.

    discount_percent is a whole number, e.g. 20 means 20% off.

    BUG (seeded for the "real bug" CI Sentinel demo scenario):
    missing the /100 conversion, so discount_percent is used as a raw
    multiplier instead of a percentage — a 20% discount wipes out (and
    inverts) the price instead of taking 20% off it.
    """
    return price - (price * discount_percent)


def total_with_tax(subtotal: float, tax_rate: float = 0.08) -> float:
    return round(subtotal * (1 + tax_rate), 2)
