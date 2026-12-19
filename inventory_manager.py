
# ==========================================
# PROJECT: OOP INVENTORY MANAGEMENT SYSTEM
# ==========================================


# Product class
class Product:

    def __init__(self, product_id, name, price, stock):

        # Product attributes
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock

    # Update product stock
    def update_stock(self, new_stock):

        if new_stock < 0:

            raise ValueError("Stock cannot be negative.")

        self.stock = new_stock

    # Calculate product inventory value
    @property
    def inventory_value(self):

        return self.price * self.stock

    # Display product information
    def display(self):

        print(
            f"ID: {self.product_id} | "
            f"Name: {self.name} | "
            f"Price: {self.price} | "
            f"Stock: {self.stock}"
        )


# Inventory class
class Inventory:

    def __init__(self):

        # Store Product objects
        self.products = []

    # Add product
    def add_product(self, product):

        # Prevent duplicate product IDs
        for existing in self.products:

            if existing.product_id == product.product_id:

                raise ValueError("Product ID already exists.")

        self.products.append(product)

        print(product.name, "added successfully.")

    # Display all products
    def display_all(self):

        print("\n--- PRODUCT INVENTORY ---")

        for product in self.products:

            product.display()

    # Search product by ID
    def search_product(self, product_id):

        for product in self.products:

            if product.product_id == product_id:

                return product

        return None

    # Calculate complete inventory value
    def calculate_total_value(self):

        total = 0

        for product in self.products:

            total += product.inventory_value

        return total

    # Find low-stock products
    def low_stock_products(self, minimum_stock=10):

        low_stock = []

        for product in self.products:

            if product.stock < minimum_stock:

                low_stock.append(product)

        return low_stock


# Main application
def main():

    # Create inventory object
    inventory = Inventory()

    # Create product objects
    milk = Product(1, "Milk", 120, 5)

    bread = Product(2, "Bread", 80, 20)

    rice = Product(3, "Rice", 250, 8)

    # Add products to inventory
    inventory.add_product(milk)

    inventory.add_product(bread)

    inventory.add_product(rice)

    # Display inventory
    inventory.display_all()

    # Search product
    print("\n--- SEARCH PRODUCT ---")

    result = inventory.search_product(1)

    if result is not None:

        result.display()

    else:

        print("Product not found.")

    # Update stock
    print("\n--- UPDATE STOCK ---")

    milk.update_stock(15)

    print("Milk stock updated:", milk.stock)

    # Calculate inventory value
    print("\n--- INVENTORY VALUE ---")

    total = inventory.calculate_total_value()

    print("Total inventory value:", total)

    # Display low-stock products
    print("\n--- LOW STOCK PRODUCTS ---")

    low_stock = inventory.low_stock_products()

    for product in low_stock:

        print(product.name, "Stock:", product.stock)


# Program entry point
if __name__ == "__main__":

    main()
