import random
from product import Product
from product_manager import ProductManager
from cart import Cart

def main():
    product_manager = ProductManager()
    cart = Cart()

    product1 = Product("Laptop", 999, 10)
    product2 = Product("Mouse", 29.99, 5)
    product3 = Product("Keyboard", 49.99, 15)
    product4 = Product("Monitor", 199.99, 8)

    product_manager.add_product(product1)
    product_manager.add_product(product2)
    product_manager.add_product(product3)
    product_manager.add_product(product4)

    product_manager.display_products()
    print(f"Inventory value: ${product_manager.total_inventory_value():.2f}")

    for product in random.sample(product_manager.products, 3):
        cart.add_item(product, 1)

    cart.display_cart()
    print(f"Total cart value: ${cart.calculate_total():.2f}")

if __name__ == "__main__":
    main()