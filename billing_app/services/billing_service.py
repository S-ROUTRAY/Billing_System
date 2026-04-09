from billing_app.models import Product
import math

def calculate_bill(items):
    total = 0
    total_without_tax = 0
    total_tax = 0
    detailed_items = []

    for item in items:
        product = Product.objects.get(product_id=item['product_id'])
        quantity = item['quantity']

        unit_price = product.price
        purchase_price = unit_price * quantity

        tax = purchase_price * (product.tax_percentage / 100)
        total_price = purchase_price + tax

        total += total_price
        total_without_tax += purchase_price
        total_tax += tax

        detailed_items.append({
            "product": product.name,
            "unit_price": unit_price,
            "quantity": quantity,
            "purchase_price": purchase_price,
            "tax_percent": product.tax_percentage,
            "tax": tax,
            "total": total_price
        })

    # rounding logic
    rounded_value = math.floor(total)
    balance = rounded_value - total

    # denomination logic (basic)
    denominations_list = [2000, 500, 200, 100, 50, 20, 10, 5, 1]
    denominations = {}

    remaining = int(abs(balance))

    for note in denominations_list:
        count = remaining // note
        if count:
            denominations[note] = count
            remaining %= note

    return total, detailed_items, total_without_tax, total_tax, rounded_value, balance, denominations