
# CANTEEN UNDO LAST ACTION SYSTEM

menu = {
    "Idly": 30,
    "Dosa": 40,
    "Meals": 80,
    "Puri": 35
}

history = []

while True:
    print("\n===== CANTEEN MANAGEMENT SYSTEM =====")
    print("1. Display Menu")
    print("2. Add Item")
    print("3. Delete Item")
    print("4. Update Item Price")
    print("5. Undo Last Action")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Display Menu
    if choice == "1":
        print("\nCurrent Canteen Menu:")
        for item, price in menu.items():
            print(item, ":", price)

    # Add Item
    elif choice == "2":
        item = input("Enter item name: ").strip().title()

        if item in menu:
            print("Item already exists!")
        else:
            try:
                price = float(input("Enter item price: "))

                if price <= 0:
                    print("Price must be positive!")
                    continue

                history.append(menu.copy())
                menu[item] = price
                print("Item added successfully!")

            except ValueError:
                print("Please enter a valid price!")

    # Delete Item
    elif choice == "3":
        item = input("Enter item name to delete: ").strip().title()

        if item in menu:
            history.append(menu.copy())
            del menu[item]
            print("Item deleted successfully!")
        else:
            print("Item not found!")

    # Update Item Price
    elif choice == "4":
        item = input("Enter item name to update: ").strip().title()

        if item in menu:
            try:
                price = float(input("Enter new price: "))

                if price <= 0:
                    print("Price must be positive!")
                    continue

                history.append(menu.copy())
                menu[item] = price
                print("Price updated successfully!")

            except ValueError:
                print("Please enter a valid price!")
        else:
            print("Item not found!")

    # Undo Last Action
    elif choice == "5":
        if history:
            old_menu = history.pop()
            menu.clear()
            menu.update(old_menu)
            print("Last action undone successfully!")
        else:
            print("No actions available to undo!")

    # Exit
    elif choice == "6":
        print("Thank you for using Canteen Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
