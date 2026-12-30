
# Day 2: Shop Inventory Manager
# Fictional Shop: SmartMart General Store

inventory = [
    {"sku": "SM101", "name": "Wireless Mouse", "category": "Electronics", "price": 1800, "stock": 12},
    {"sku": "SM102", "name": "USB Keyboard", "category": "Electronics", "price": 2500, "stock": 8},
    {"sku": "SM103", "name": "Notebook", "category": "Stationery", "price": 250, "stock": 20},
    {"sku": "SM104", "name": "Blue Pen", "category": "Stationery", "price": 50, "stock": 4},
    {"sku": "SM105", "name": "Water Bottle", "category": "Accessories", "price": 700, "stock": 15},
    {"sku": "SM106", "name": "Desk Lamp", "category": "Electronics", "price": 3200, "stock": 3},
    {"sku": "SM107", "name": "School Bag", "category": "Accessories", "price": 2800, "stock": 7},
    {"sku": "SM108", "name": "Calculator", "category": "Stationery", "price": 1200, "stock": 5},
    {"sku": "SM109", "name": "Phone Stand", "category": "Accessories", "price": 450, "stock": 10},
    {"sku": "SM110", "name": "Headphones", "category": "Electronics", "price": 4000, "stock": 2}
]


# 1. Add a new product
def add_product(sku, name, category, price, stock):
    for product in inventory:
        if product["sku"].lower() == sku.lower():
            print(f"Error: SKU {sku} already exists!")
            return False

    if not sku.strip() or not name.strip() or not category.strip():
        print("Error: SKU, name and category cannot be empty!")
        return False

    if price <= 0 or stock < 0:
        print("Error: Price must be positive and stock cannot be negative!")
        return False

    new_product = {
        "sku": sku,
        "name": name,
        "category": category,
        "price": price,
        "stock": stock
    }

    inventory.append(new_product)
    print(f"Success: {name} added to inventory!")
    return True


# 2. Update product stock
def update_stock(sku, quantity_change):
    for product in inventory:
        if product["sku"].lower() == sku.lower():

            new_stock = product["stock"] + quantity_change

            if new_stock < 0:
                print(
                    f"Error: Not enough stock for {product['name']}! "
                    f"Available stock: {product['stock']}"
                )
                return False

            product["stock"] = new_stock
            print(
                f"Success: {product['name']} stock updated. "
                f"New stock: {new_stock}"
            )
            return True

    print(f"Error: Product with SKU {sku} not found!")
    return False


# 3. Search products by name
def search_products(keyword):
    results = []

    for product in inventory:
        if keyword.lower() in product["name"].lower():
            results.append(product)

    if results:
        print(f"\nSearch results for '{keyword}':")
        for product in results:
            print(
                f"{product['sku']} | {product['name']} | "
                f"{product['category']} | "
                f"PKR {product['price']:,} | Stock: {product['stock']}"
            )
    else:
        print(f"No products found for '{keyword}'.")

    return results


# 4. Low stock report
def low_stock_report(threshold=5):
    low_stock = []

    for product in inventory:
        if product["stock"] <= threshold:
            low_stock.append(product)

    low_stock.sort(key=lambda product: product["stock"])

    print(f"\nLow Stock Report (Threshold: {threshold})")
    print("-" * 65)

    if not low_stock:
        print("No low-stock products found.")
    else:
        for product in low_stock:
            print(
                f"{product['sku']} | {product['name']} | "
                f"Stock: {product['stock']}"
            )

    return low_stock


# 5. Calculate total inventory value
def inventory_value():
    total = sum(
        product["price"] * product["stock"]
        for product in inventory
    )

    formatted_total = f"PKR {total:,.2f}"
    return formatted_total


# Display all products
def display_inventory():
    print("\nCOMPLETE SHOP INVENTORY")
    print("-" * 85)
    print(
        f"{'SKU':<10} {'Product Name':<20} "
        f"{'Category':<15} {'Price':>12} {'Stock':>8}"
    )
    print("-" * 85)

    for product in inventory:
        print(
            f"{product['sku']:<10} "
            f"{product['name']:<20} "
            f"{product['category']:<15} "
            f"{product['price']:>12,} "
            f"{product['stock']:>8}"
        )

    print("-" * 85)


# Main demo sequence
def main():
    print("=" * 55)
    print(" SMARTMART GENERAL STORE - INVENTORY MANAGER")
    print("=" * 55)

    # Display initial inventory
    display_inventory()

    # Test 1: Add a new product
    print("\n--- ADD PRODUCT ---")
    add_product("SM111", "Smart Watch", "Electronics", 5500, 6)

    # Test 2: Update stock (successful sale)
    print("\n--- UPDATE STOCK ---")
    update_stock("SM101", -2)

    # Test 3: Restock a product
    update_stock("SM104", 10)

    # Test 4: Search product (case-insensitive)
    print("\n--- SEARCH PRODUCTS ---")
    search_products("mouse")

    # Test 5: Low stock report
    print("\n--- LOW STOCK REPORT ---")
    low_stock_report(threshold=5)

    # Test 6: Total inventory value
    print("\n--- INVENTORY VALUE ---")
    print("Total Stock Value:", inventory_value())

    # Test 7: Deliberate duplicate SKU error
    print("\n--- TEST DUPLICATE SKU ---")
    add_product("SM101", "Gaming Mouse", "Electronics", 3000, 5)

    # Test 8: Deliberate overselling error
    print("\n--- TEST OVERSELLING ---")
    update_stock("SM106", -100)

    # Final inventory
    print("\n--- FINAL INVENTORY ---")
    display_inventory()

    print("\nInventory demonstration completed successfully!")


if __name__ == "__main__":
    main()
