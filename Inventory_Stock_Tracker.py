# Inventory Stock Tracker

inventory = {
    "Aisle-1": {
        "Bin-1": ["P101", "Laptop", 10, 5],
        "Bin-2": ["P102", "Mouse", 25, 10]
    },

    "Aisle-2": {
        "Bin-1": ["P103", "Keyboard", 8, 5],
        "Bin-2": ["P104", "Headphone", 3, 5]
    }
}


# Display all inventory
def display_inventory():
    print("\n----- CURRENT INVENTORY -----")

    for aisle, bins in inventory.items():
        print("\n", aisle)

        for bin_no, item in bins.items():
            print(
                bin_no,
                "| ID:", item[0],
                "| Item:", item[1],
                "| Quantity:", item[2],
                "| Minimum:", item[3]
            )


# Search for an item
def search_item(item_id):

    for aisle, bins in inventory.items():

        for bin_no, item in bins.items():

            if item[0] == item_id:
                print("\nItem Found!")
                print("Aisle:", aisle)
                print("Bin:", bin_no)
                print("Item:", item[1])
                print("Quantity:", item[2])

                return item

    print("Item not found!")
    return None


# Update stock
def update_stock(item_id, new_quantity):

    item = search_item(item_id)

    if item is not None:
        item[2] = new_quantity

        print("Stock updated successfully.")

        # Low stock warning
        if item[2] < item[3]:
            print("WARNING: Stock is below minimum threshold!")


# Main Program

while True:

    print("\n===== INVENTORY STOCK TRACKER =====")
    print("1. Display Inventory")
    print("2. Search Item")
    print("3. Update Stock")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_inventory()

    elif choice == "2":
        item_id = input("Enter Item ID: ")
        search_item(item_id)

    elif choice == "3":
        item_id = input("Enter Item ID: ")
        quantity = int(input("Enter new quantity: "))

        update_stock(item_id, quantity)

    elif choice == "4":
        print("Inventory Tracker Closed.")
        break

    else:
        print("Invalid choice!")
