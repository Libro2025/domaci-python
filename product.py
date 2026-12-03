class Product:

    number_of_products = 0

    def __init__(self, name, price, amount):
        self.name = name
        self.price = price
        self.amount = amount
        Product.number_of_products += 1

product_1 = Product("Phone", 120, 1)

product_2 = Product("TW", 750, 1)
print(product_1.name)
print(product_2.name)
print(Product.number_of_products)
