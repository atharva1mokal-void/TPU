def cafe_billing_system():
    menu = {
        1: ("Espresso", 120.0),
        2: ("Cappuccino", 160.0),
        3: ("Cold Coffee", 180.0),
        4: ("Masala Chai", 45.0),
        5: ("Veg Grilled Sandwich", 140.0),
        6: ("Cheese Garlic Bread", 130.0),
        7: ("Chocolate Brownie", 110.0),
    }

    cart = {}  # item_id -> quantity

    print("\n=== Café Menu ===")
    for item_id, (name, price) in menu.items():
        print(f"{item_id}. {name:<22} ₹{price:.2f}")
    print("=" * 36)
    print("Enter 0 when done ordering.\n")

    while True:
        raw_choice = input("Select item number (or 0 to finish): ").strip()
        try:
            choice = int(raw_choice)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 0:
            break

        if choice not in menu:
            print("Item not on the menu. Try again.")
            continue

        item_name, price = menu[choice]
        while True:
            raw_qty = input(f"Quantity for {item_name}: ").strip()
            try:
                qty = int(raw_qty)
                if qty <= 0:
                    print("Quantity must be greater than 0.")
                    continue
                break
            except ValueError:
                print("Please enter a valid quantity.")

        cart[choice] = cart.get(choice, 0) + qty
        print(f"Added {qty} x {item_name} (₹{price * qty:.2f})\n")

    print("\n" + "=" * 42)
    print("               CAFÉ BILL")
    print("=" * 42)

    if not cart:
        print("No items ordered.")
        print("=" * 42)
        return

    subtotal = 0.0
    for item_id, qty in cart.items():
        name, price = menu[item_id]
        line_total = price * qty
        subtotal += line_total
        print(f"{name:<22} x{qty:<2}  ₹{line_total:>7.2f}")

    print("-" * 42)
    print(f"{'Total Amount':<26} ₹{subtotal:>7.2f}")
    print("=" * 42)


if __name__ == "__main__":
    cafe_billing_system()