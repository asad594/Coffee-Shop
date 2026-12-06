"""Saves completed orders to a CSV file and reads them back."""

import csv
import os
from datetime import datetime

HISTORY_FILE = "orders.csv"
FIELDS = ["time", "customer", "items", "discount", "total"]


def save_order(order, path=HISTORY_FILE):
    new_file = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow({
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "customer": order.customer,
            "items": sum(q for _, _, q in order.items),
            "discount": order.discount_code or "-",
            "total": order.total(),
        })


def load_history(path=HISTORY_FILE):
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def history_text(path=HISTORY_FILE):
    rows = load_history(path)
    if not rows:
        return "No orders yet."
    lines = [f"{'Time':<18}{'Customer':<14}{'Items':>6}{'Discount':>13}{'Total':>8}"]
    for r in rows:
        lines.append(
            f"{r['time']:<18}{r['customer']:<14}{r['items']:>6}{r['discount']:>13}{r['total']:>8}"
        )
    lines.append(f"Orders: {len(rows)}   Sales: Rs {sum(int(r['total']) for r in rows)}")
    return "\n".join(lines)
