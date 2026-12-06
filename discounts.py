"""Discount codes accepted at the Coffee Shop."""

DISCOUNT_CODES = {
    "STUDENT10": 10,     # 10% off for students
    "HAPPYHOUR15": 15,   # 15% off during happy hour
    "LOYAL20": 20,       # 20% off for loyalty card holders
}


def discount_percent(code):
    """Return the discount percentage for a code, or raise KeyError."""
    code = code.strip().upper()
    if code not in DISCOUNT_CODES:
        raise KeyError(f"Invalid discount code: {code}")
    return DISCOUNT_CODES[code]
