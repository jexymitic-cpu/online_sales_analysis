


class ProductManager:
    def __init__(self):
        self.products = []
    def add_product(self, product):
        self.products.append(product)
    def display_products(self):
        for product in self.products:
            product.display_info()
    def total_inventory_value(self):
        total_value = 0
        for product in self.products:
            total_value += product.price * product.quantity
        return total_value