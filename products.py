class Products:
    def search(self):
        print("search for the order")

    def get_product_id(self):
        print('get the product id')

    def add_to_cart(self):
        print('add to the cart')

    def create_order(self):
        print('creating the order')

#If you run this file directly then the __name__ value is __main__, if you run the sample.py then the __name__value here will be products, then the __name__ value in sample will be __main__
print(f"the vale of name is{__name__}")

if __name__ == '__main__':
    print('this is method inside products')
    products = Products()
    products.search()
    products.get_product_id()
    products.add_to_cart()
    products.create_order()
