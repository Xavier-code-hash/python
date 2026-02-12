class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def display(self):
        return f"Product: {self.name} | Price: ${self.price} | Stock: {self.stock}"


class Customer:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display(self):
        return f"Customer: {self.name} ({self.email})"


class Cart:
    def __init__(self):
        self.items = []

    def add_product(self, product):
        if product.stock > 0:
            self.items.append(product)
            product.stock -= 1
        else:
            print(f"Sorry, {product.name} is out of stock.")

    def remove_product(self, product):
        if product in self.items:
            self.items.remove(product)
            product.stock += 1

    def view_cart(self):
        if not self.items:
            return "Your cart is empty."
        item_list = [p.name for p in self.items]
        return f"Cart items: {', '.join(item_list)}"


class Order:
    def __init__(self, customer_order, cart):
        self.customer = customer_order
        self.items = cart.items
        self.total = 0

    def calculate_total(self):
        self.total = sum(item.price for item in self.items)
        return self.total

    def checkout(self):
        total = self.calculate_total()
        if total > 0:
            return f"Order confirmed for {self.customer.name}. Total: ${total}"
        return "Checkout failed: No items in order."

product1 = Product("Milkshake", 5, 100)
product2 = Product("Burger", 12, 50)

customer = Customer("June Smith", "june@example.com")

my_cart = Cart()
my_cart.add_product(product1)
my_cart.add_product(product2)

my_order = Order(customer, my_cart)
print(customer.display())
print(my_cart.view_cart())
print(my_order.checkout())