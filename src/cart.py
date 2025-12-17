def apply_discount(price, discount):
    """Calculates the price after a percentage discount."""
    return price - (price * (discount / 100))

def calculate_tax(subtotal, tax_rate):
    """Calculates the tax amount."""
    return subtotal * tax_rate
