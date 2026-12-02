class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Order:
    def __init__(self):
        self.items = {}  # {Item: quantity}

    def add(self, item, qty):
        if qty > 0:
            self.items[item] = self.items.get(item, 0) + qty
            print(f"Added {qty} x {item.name}")
        else:
            print("Quantity must be greater than 0.")

    def total(self):
        return sum(item.price * qty for item, qty in self.items.items())

    def print_bill(self):
        print("\n--- Final Bill ---")
        for item, qty in self.items.items():
            print(f"{item.name} x {qty} = ₹{item.price * qty:.2f}")
        print(f"Total: ₹{self.total():.2f}")


menu = {
    1: Item("Espresso", 120),
    2: Item("Cappuccino", 160),
    3: Item("Cold Coffee", 180),
    4: Item("Masala Chai", 45),
    5: Item("Veg Sandwich", 140),
    6: Item("Brownie", 110),
}

print("--- Café Menu ---")
for num, item in menu.items():
    print(f"{num}. {item.name} - ₹{item.price:.2f}")

order = Order()

while True:
    choice = input("\nItem number (0 to finish): ")
    if choice == "0":
        break
    if not choice.isdigit() or int(choice) not in menu:
        print("Invalid item.")
        continue

    qty = input("Quantity: ")
    if not qty.isdigit():
        print("Enter a valid number.")
        continue

    order.add(menu[int(choice)], int(qty))

order.print_bill()