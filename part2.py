
class Product:
    def __init__(self, name, quantity):
    
        self.name = name
        self.quantity = int(quantity)


class Store:
    def __init__(self):
        self.__products = []

    def add_product(self, name, quantity):

        product = Product(name, quantity)
        self.__products.append(product)

    def show_products(self):
        
        print("Product List:")
        for i, p in enumerate(self.__products, start=1):
            print(f"{i}. {p.name} - {p.quantity} units")


my_store = Store()
my_store.add_product("Apple", 15)
my_store.add_product("Orange", 20)
my_store.show_products()