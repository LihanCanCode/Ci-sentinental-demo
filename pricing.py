def apply_discount(price: float, discount_percent: float) -> float:
    """Apply a percentage discount to a price."""
    return price * (1 - discount_percent / 100.0)

def total_with_tax(subtotal: float, tax_rate: float = 0.08) -> float:
    """Calculate total price including tax."""
    return round(subtotal * (1 + tax_rate), 2)
