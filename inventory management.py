def main():
    inventory = {}
    
    print("=== Initialize Inventory System ===")
    
    while True:
        try:
            num_items = int(input("How many unique items are in your store today? "))
            if num_items > 0:
                break
            else:
                print("Please enter a number greater than 0.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            
    print("\n--- Setup Phase: Enter Item Details ---")
    current_item = 1
    while current_item <= num_items:
        name = input(f"Enter the name of item #{current_item}: ").lower().strip()
        
        if name in inventory:
            print("That item already exists. Please enter a different item.")
            continue  
            
        try:
            quantity = int(input(f"Enter initial stock quantity for '{name}': "))
            if quantity < 0:
                print("Stock cannot be negative. Setting stock to 0.")
                quantity = 0
                
            inventory[name] = quantity
            current_item += 1  
            print(f"Successfully added {name} to the system.\n")
        except ValueError:
            print("Invalid quantity. Please restart setup for this specific item.")

    print("=== Welcome to the Campus Store Inventory System ===")
    
    while True:
        print("\nAvailable Options:")
        print("1. View Inventory")
        print("2. Update Item Quantity")
        print("3. Check Low Stock")
        print("4. Exit")
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == "1":
            print("\n--- Current Inventory ---")
            if not inventory:
                print("The inventory is currently empty.")
            else:
                for item, qty in inventory.items():
                    print(f"- {item.capitalize()}: {qty} units")
                
        elif choice == "2":
            item_name = input("Enter the item name to update: ").lower().strip()
            
            if item_name in inventory:
                action = input("Type 'add' to restock or 'remove' to sell: ").lower().strip()
                try:
                    amount = int(input("Enter the quantity: "))
                    
                    if action == "add":
                        inventory[item_name] += amount
                        print(f"Successfully added {amount} to {item_name}.")
                    elif action == "remove":
                        if amount <= inventory[item_name]:
                            inventory[item_name] -= amount
                            print(f"Successfully removed {amount} from {item_name}.")
                        else:
                            print("Error: Not enough stock available.")
                    else:
                        print("Invalid action. Use 'add' or 'remove'.")
                except ValueError:
                    print("Error: Quantity must be a valid whole number.")
            else:
                print(f"Item '{item_name}' does not exist in the inventory.")
                
        elif choice == "3":
            print("\n--- Low Stock Alert (< 10 units) ---")
            has_low_stock = False
            for item, qty in inventory.items():
                if qty < 10:
                    print(f"Warning: {item.capitalize()} is running low ({qty} left).")
                    has_low_stock = True
            
            if not has_low_stock:
                print("All items are sufficiently stocked!")
                
        elif choice == "4":
            print("\nClosing application. Have a great day!")
            break  
            
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()