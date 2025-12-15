def apply_discount(price, discount_percentage):
    if discount_percentage < 0 or discount_percentage > 100:
        raise ValueError("Discount must be between 0 and 100")
    final_price = price - (price * (discount_percentage / 100))
    if final_price < 0:
        return 0.0
    return final_price

def calculate_tax(subtotal, tax_rate):
    return subtotal * tax_rate
