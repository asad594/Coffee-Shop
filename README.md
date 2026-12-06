# Bean & Brew Coffee Shop

A console application for a small coffee shop, built for **Software Construction Lab 10 (Version Control)**.

## Features
- Show the menu with Small / Medium / Large prices
- Add and remove items from a customer's order
- 5% sales tax on every bill
- Discount codes: `STUDENT10`, `HAPPYHOUR15`, `LOYAL20`
- Order history saved to `orders.csv`

## How to run
```bash
git clone https://github.com/asad594/Coffee-Shop.git
cd Coffee-Shop
python main.py
```

## Run the tests
```bash
python -m unittest -v
```

## Project structure
| File | Purpose |
|------|---------|
| `menu.py` | Menu items and prices |
| `order.py` | Order, subtotal, discount, tax and receipt |
| `discounts.py` | Valid discount codes |
| `history.py` | Saves and lists completed orders |
| `main.py` | Console menu (entry point) |
| `test_*.py` | Unit tests |

## Branches used
- `main` – stable code
- `feature/discounts` – discount codes (merged with `git merge`)
- `feature/order-history` – order history (merged with `git merge --no-ff`)
