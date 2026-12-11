"""A tiny shopping cart, used to test a local coding agent."""

from config import CURRENCY, FREE_SHIPPING_OVER, SHIPPING_FEE


def new_cart():
    return {"items": [], "discount_percent": 0}


def add_item(cart, name, price, quantity=1):
    if price < 0 or quantity < 1:
        raise ValueError("price must be >= 0 and quantity >= 1")
    cart["items"].append({"name": name, "price": price, "quantity": quantity})
    return cart


def apply_discount(cart, percent):
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    cart["discount_percent"] = percent
    return cart


def subtotal(cart):
    return sum(item["price"] * item["quantity"] for item in cart["items"])


def total(cart):
    amount = subtotal(cart)
    amount = amount - cart["discount_percent"]
    if amount < FREE_SHIPPING_OVER:
        amount += SHIPPING_FEE
    return round(amount, 2)


def format_receipt(cart):
    lines = []
    for item in cart["items"]:
        line_total = item["price"] * item["quantity"]
        lines.append(f"{item['name']} x{item['quantity']}: {CURRENCY}{line_total:.2f}")
    lines.append(f"Subtotal: {CURRENCY}{subtotal(cart):.2f}")
    if cart["discount_percent"]:
        lines.append(f"Discount: {cart['discount_percent']}%")
    lines.append(f"Total: {CURRENCY}{total(cart):.2f}")
    return "\n".join(lines)
