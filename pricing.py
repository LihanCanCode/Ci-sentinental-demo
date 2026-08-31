def apply_discount(price: float, discount_percent: float) -> float:
    """Apply a percentage discount to a price."""
    if not (0 <= discount_percent <= 100):
        raise ValueError("Discount percent must be between 0 and 100")
    return price * (1.0 - discount_percent / 100.0)

def total_with_tax(price: float, tax_rate: float = 0.08) -> float:
    """Calculate total price including tax."""
    return price * (1.0 + tax_rate)
