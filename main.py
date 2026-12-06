"""Bean & Brew Coffee Shop - console application."""

from menu import menu_text
from order import Order

OPTIONS = """
1. Show menu
2. Add item to order
3. Remove item from order
4. Apply discount code
5. View bill
6. Checkout
0. Exit"""


def main():
    print("Welcome to Bean & Brew Coffee Shop!")
    order = Order(input("Customer name: ").strip() or "Walk-in")
    while True:
        print(OPTIONS)
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                print(menu_text())
            elif choice == "2":
                code = input("Item code: ")
                size = input("Size (S/M/L): ") or "M"
                qty = int(input("Quantity: ") or 1)
                order.add_item(code, size, qty)
                print("Item added.")
            elif choice == "3":
                code = input("Item code: ")
                size = input("Size (S/M/L): ") or "M"
                print("Item removed." if order.remove_item(code, size) else "Item not in order.")
            elif choice == "4":
                order.apply_discount(input("Discount code: "))
                print(f"Discount of {order.discount_rate}% applied.")
            elif choice == "5":
                print(order.receipt())
            elif choice == "6":
                print(order.receipt())
                print("Thank you! Please collect your order at the counter.")
                order = Order(input("Next customer name: ").strip() or "Walk-in")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Invalid option, try again.")
        except (KeyError, ValueError) as err:
            print(f"Error: {err}")


if __name__ == "__main__":
    main()
