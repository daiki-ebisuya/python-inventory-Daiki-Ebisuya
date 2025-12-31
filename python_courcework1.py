

class Product:
    def __init__(self, prod_id, name, brand, price, quantity, category):#initate 
        self.id = prod_id
        self.name = name
        self.brand = brand
        self.price = price
        self.quantity = quantity
        self.category = category

    def update_quantity(self, new_qty):
        self.quantity = new_qty

    def display(self):
        return (
            f"ID: {self.id} | Name: {self.name} | "
            f"Category: {self.category} | Brand: {self.brand} | "
            f"Price: ${self.price:.2f} | Quantity: {self.quantity}"
        )


class PerishableProduct(Product):
    def __init__(self, prod_id, name, brand, price, quantity, category, expiration):
        super().__init__(prod_id, name, brand, price, quantity, category)
        self.expiration = expiration

    def display(self):
        return super().display() + f" | Exp: {self.expiration}"


def load_inventory():
    try:
        with open("inventory.txt", "r") as f:
            for line in f:
                parts = line.strip().split("|")

                #perishable (7 fields)
                if len(parts) == 7:
                    pid, name, brand, price, qty, cat, exp = parts
                    product = PerishableProduct(
                        int(pid), name, brand, float(price), int(qty), cat, exp
                    )
                #normal product (6 fields)
                else:
                    pid, name, brand, price, qty, cat = parts
                    product = Product(
                        int(pid), name, brand, float(price), int(qty), cat
                    )

                key = name.lower()
                inventory[key] = product
                used_ids.add(int(pid))

    except FileNotFoundError:
        #first controle
        pass

def save_inventory():
    with open("inventory.txt", "w") as f:
        for p in inventory.values():
            #perishable product
            if isinstance(p, PerishableProduct):
                f.write(
                    f"{p.id}|{p.name}|{p.brand}|{p.price}|{p.quantity}|{p.category}|{p.expiration}\n"
                )
            else:
                f.write(
                    f"{p.id}|{p.name}|{p.brand}|{p.price}|{p.quantity}|{p.category}\n"
                )


mainMenu = (
    "1. Add Item",
    "2. View Inventory",
    "3. Update Item",
    "4. Remove Item",
    "5. Exit"
)

inventory = dict()
selectedOption = 0
categories = ["Electronic","Home","Office"]
used_ids = set()

def printMenu(menuItems):
    print("\nWelcome to the Inventory Management System!")
    print("=" * 40)
    for menu in menuItems:
        print(menu)

def addItem():
    print("\n Add Item ".center(40, "-"))

    name = input("Product name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    key = name.lower()

    if key in inventory:
        print("Item already exists in inventory!")
        return

    print("Available categories:", categories)
    category = input("Enter category: ").strip()
    brand = input("Brand name: ").strip()

    try:
        quantity = int(input("Quantity: "))
        price = float(input("Price: "))
    except ValueError:
        print("Invalid number entered.")
        return

    product_id = 100 + len(used_ids) + 1
    used_ids.add(product_id)

    perishable = input("Perishable? (yes/no): ").lower()

    if perishable == "yes":
        expiration = input("Expiration date (YYYY-MM-DD): ")
        product = PerishableProduct(product_id, name, brand, price, quantity, category, expiration)
    else:
        product = Product(product_id, name, brand, price, quantity, category)

    inventory[key] = product
    print(f"\n{name} added successfully!")


def viewInventory():
    print("\n View Inventory".center(40,"-"))

    if not inventory:
        print("Inventory is empty.")
        return

    for product in inventory.values():
        print(product.display())
        print("-" * 40)


def updateItem():
    print("\n Update Item ".center(40, "-"))

    key = input("Enter product name to update: ").strip().lower()

    if key not in inventory:
        print("Item not found.")
        return

    product = inventory[key]

    try:
        new_qty = int(input("Enter new quantity: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    product.update_quantity(new_qty)
    print("Inventory updated successfully!")


def removeItem():
    print("\n Remove Item ".center(40, "-"))

    key = input("Enter product name to remove: ").strip().lower()

    if key in inventory:
        removed = inventory.pop(key)#delete by pop()
        print(f"Item '{removed.name}' removed successfully!")
    else:
        print("Item not found.")

load_inventory()
while selectedOption != 5:
    printMenu(mainMenu)

    try:
        selectedOption = int(input("Select option (1–5): "))#range
    except ValueError:
        print("Please enter a number!")
        continue

    if selectedOption == 1:
        addItem()
    elif selectedOption == 2:
        viewInventory()
    elif selectedOption == 3:
        updateItem()
    elif selectedOption == 4:
        removeItem()
    elif selectedOption == 5:
        print("Saving inventory to file...")
        save_inventory()
        print("Goodbye!")
    else:
        print("Invalid choice. Try again.")
