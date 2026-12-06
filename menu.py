"""Menu of the Coffee Shop.

Every item has a short code, a display name and a price for each cup size.
Prices are in Pakistani Rupees (Rs).
"""

SIZES = {"S": "Small", "M": "Medium", "L": "Large"}

MENU = {
    "C1": ("Espresso", {"S": 350, "M": 420, "L": 490}),
    "C2": ("Cappuccino", {"S": 450, "M": 550, "L": 650}),
    "C3": ("Cafe Latte", {"S": 480, "M": 580, "L": 680}),
    "C4": ("Caramel Macchiato", {"S": 550, "M": 650, "L": 750}),
    "C5": ("Iced Americano", {"S": 400, "M": 480, "L": 560}),
    "T1": ("Chai Latte", {"S": 300, "M": 380, "L": 450}),
    "B1": ("Chocolate Brownie", {"S": 320, "M": 320, "L": 320}),
    "B2": ("Blueberry Muffin", {"S": 280, "M": 280, "L": 280}),
}


def get_price(code, size):
    """Return the price of one item in the given size."""
    code, size = code.upper(), size.upper()
    if code not in MENU:
        raise KeyError(f"Unknown item code: {code}")
    if size not in SIZES:
        raise KeyError(f"Unknown size: {size}")
    return MENU[code][1][size]


def get_name(code):
    return MENU[code.upper()][0]


def menu_text():
    """Return the menu as a printable table."""
    lines = [
        "=" * 52,
        "            BEAN & BREW COFFEE SHOP - MENU",
        "=" * 52,
        f"{'Code':<6}{'Item':<22}{'Small':>8}{'Medium':>8}{'Large':>8}",
        "-" * 52,
    ]
    for code, (name, prices) in MENU.items():
        lines.append(
            f"{code:<6}{name:<22}{prices['S']:>8}{prices['M']:>8}{prices['L']:>8}"
        )
    lines.append("=" * 52)
    return "\n".join(lines)
