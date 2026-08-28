from pricing import apply_discount, total_with_tax


def test_apply_discount_twenty_percent():
    # A $100 item with a 20% discount should cost $80.
    assert apply_discount(100.0, 20) == 80.0


def test_total_with_tax_default_rate():
    assert total_with_tax(80.0) == 86.4
