def show_stock(inventory):
    print("\n--- CURRENT INVENTORY ---")
    print(f"{'Code':<8} {'Product Name':<18} {'Price':>8} {'Stock':>8}")
    print("-" * 46)
    for code, details in inventory.items():
        print(f"{code:<8} {details['name']:<18} {details['price']:>7.2f}$ {details['stock']:>8}")
    print("-" * 46)


def sell_item(inventory):
    code = input("Enter product code to sell: ").strip().upper()
    if code not in inventory:
        print("Error: Product code not found.")
        return

    try:
        qty = int(input("Enter quantity to sell: "))
        if qty <= 0:
            print("Error: Quantity must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    if qty > inventory[code]["stock"]:
        print(f"Error: Insufficient stock. Only {inventory[code]['stock']} left.")
    else:
        inventory[code]["stock"] -= qty
        total_sale = qty * inventory[code]["price"]
        print(f"Sold {qty}x {inventory[code]['name']} for ${total_sale:.2f}.")


def restock_item(inventory):
    code = input("Enter product code to restock: ").strip().upper()
    if code not in inventory:
        print("Error: Product code not found.")
        return

    try:
        qty = int(input("Enter quantity to add: "))
        if qty <= 0:
            print("Error: Quantity must be greater than zero.")
            return
    except ValueError:
        print("Error: Please enter a valid integer.")
        return

    inventory[code]["stock"] += qty
    print(f"Restocked {inventory[code]['name']}. New stock: {inventory[code]['stock']}")


def print_report(inventory):
    total_units = 0
    total_value = 0.0
    low_stock_items = []

    for code, details in inventory.items():
        total_units += details["stock"]
        total_value += details["stock"] * details["price"]
        if details["stock"] < 5:
            low_stock_items.append(f"{details['name']} ({code})")

    print("\n=== INVENTORY SUMMARY REPORT ===")
    print(f"Total Distinct Products : {len(inventory)}")
    print(f"Total Units in Stock    : {total_units}")
    print(f"Total Inventory Value   : ${total_value:.2f}")
    if low_stock_items:
        print(f"Low Stock Alert (<5)    : {', '.join(low_stock_items)}")
    else:
        print("Low Stock Alert (<5)    : None")
    print("================================\n")


def main():
    inventory = {
        "P101": {"name": "Wireless Mouse", "price": 25.00, "stock": 12},
        "P102": {"name": "Mechanical Keyboard", "price": 75.50, "stock": 4},
        "P103": {"name": "USB-C Hub", "price": 32.00, "stock": 8},
        "P104": {"name": "Webcam 1080p", "price": 50.00, "stock": 3},
    }

    while True:
        print("\nCommands: [show] Stock | [sell] Item | [restock] Item | [report] Summary | [exit] Quit")
        command = input("Enter command: ").strip().lower()

        if command == "show":
            show_stock(inventory)
        elif command == "sell":
            sell_item(inventory)
        elif command == "restock":
            restock_item(inventory)
        elif command == "report":
            print_report(inventory)
        elif command == "exit":
            print("Exiting Inventory Desk. Goodbye!")
            break
        else:
            print("Invalid command. Please try again.")


if __name__ == "__main__":
    main()

