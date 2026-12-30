class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def calculate_total(self):
        return self.price * self.quantity

class Bill:
    def __init__(self):
        self.products = []
        self.tax_rate = 18

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        subtotal = 0

        for product in self.products:
            subtotal += product.calculate_total()

        tax = subtotal * self.tax_rate / 100
        final_total = subtotal + tax

        return subtotal, tax, final_total

    def display_bill(self):
        print("\n========== FINAL BILL ==========")
        print("Product      Price   Qty   Total")
        print("--------------------------------")

        for product in self.products:
            print(f"{product.name:<12} {product.price:<7} "
                  f"{product.quantity:<5} "
                  f"{product.calculate_total()}")

        subtotal, tax, final_total = self.calculate_total()

        print("--------------------------------")
        print("Subtotal:", subtotal)
        print("Tax:", tax)
        print("Final Amount:", final_total)

p1 = Product("Laptop", 50000, 1)
p2 = Product("Mouse", 500, 2)
p3 = Product("Keyboard", 1000, 1)

bill = Bill()

bill.add_product(p1)
bill.add_product(p2)
bill.add_product(p3)

bill.display_bill()