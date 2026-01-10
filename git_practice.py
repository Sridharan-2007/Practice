# Simple Inventory System

def add_item(inventory, item_name, price, quantity):
    """
    PROBLEM 1: This function allows adding an item even if quantity is negative.
    Fix it so it only adds the item if quantity > 0.
    """
    inventory.append({
        "name": item_name,
        "price": price,
        "quantity": quantity
    })
    return inventory

def calculate_total_value(inventory):
    """
    PROBLEM 2: The math here is wrong. 
    It is currently adding the price and quantity instead of multiplying them.
    Fix the formula: (price * quantity)
    """
    total = 0
    for item in inventory:
        total += item["price"] + item["quantity"] # Bug here
    return total

def get_low_stock_items(inventory, threshold):
    """
    PROBLEM 3: This function is empty. 
    It should return a list of names of items where quantity is less than the threshold.
    """
    low_stock = []
    # Write the loop here
    return low_stock

# --- Test Area ---
my_items = []
my_items = add_item(my_items, "Laptop", 1200, 3)
my_items = add_item(my_items, "Mouse", 25, -5) # This should not be allowed!

print("Current Inventory:", my_items)
print("Total Value:", calculate_total_value(my_items))


"""over"""