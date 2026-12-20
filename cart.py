class Cart:
    def __init__(self):
        self.cart_items = []

    def add_item(self, product, quantity):
        if 0 < quantity <= product.quantity:
            self.cart_items.append((product, quantity))
            product.update_quantity(product.quantity - quantity)
            return True
        return False

    def calculate_total(self):
        total = 0
        for product, quantity in self.cart_items:
            total += product.price * quantity
        return total

    def display_cart(self):
        for product, quantity in self.cart_items:
            print(f"Product: {product.name}, Quantity: {quantity}, Price: ${product.price:.2f}")