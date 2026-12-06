"""Order handling for the Coffee Shop."""

from discounts import discount_percent
from menu import SIZES, get_name, get_price

TAX_RATE = 0.05  # 5% sales tax


class Order:
    def __init__(self, customer="Walk-in"):
        self.customer = customer
        self.items = []  # list of [code, size, quantity]
        self.discount_code = None
        self.discount_rate = 0

    def add_item(self, code, size="M", quantity=1):
        if quantity < 1:
            raise ValueError("Quantity must be at least 1")
        get_price(code, size)  # validates code and size
        for line in self.items:
            if line[0] == code.upper() and line[1] == size.upper():
                line[2] += quantity
                return
        self.items.append([code.upper(), size.upper(), quantity])

    def remove_item(self, code, size="M"):
        for line in self.items:
            if line[0] == code.upper() and line[1] == size.upper():
                self.items.remove(line)
                return True
        return False

    def apply_discount(self, code):
        self.discount_rate = discount_percent(code)
        self.discount_code = code.strip().upper()

    def subtotal(self):
        return sum(get_price(c, s) * q for c, s, q in self.items)

    def discount(self):
        return round(self.subtotal() * self.discount_rate / 100)

    def tax(self):
        return round((self.subtotal() - self.discount()) * TAX_RATE)

    def total(self):
        return self.subtotal() - self.discount() + self.tax()

    def receipt(self):
        lines = ["-" * 44, f"Customer: {self.customer}", "-" * 44]
        for code, size, qty in self.items:
            amount = get_price(code, size) * qty
            label = f"{qty} x {get_name(code)} ({SIZES[size]})"
            lines.append(f"{label:<34}{amount:>10}")
        lines.append("-" * 44)
        lines.append(f"{'Subtotal':<34}{self.subtotal():>10}")
        if self.discount_code:
            label = f"Discount {self.discount_code} ({self.discount_rate}%)"
            lines.append(f"{label:<34}{-self.discount():>10}")
        lines.append(f"{'Sales tax (5%)':<34}{self.tax():>10}")
        lines.append(f"{'TOTAL (Rs)':<34}{self.total():>10}")
        lines.append("-" * 44)
        return "\n".join(lines)
