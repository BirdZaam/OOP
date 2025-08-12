class OnlineShop:
    def __init__(self, name, url):
        self.name = name            
        self.url = url
        self.products = []          

    def addingItemsToCart(self, customer, product, quantity):
        item = {"product": product, "quantity": int(quantity)}
        customer.cart.append(item)  

    def checkOut(self, customer):
        total_cost = sum(i["product"].price * i["quantity"] for i in customer.cart)
        order_id = len(customer.past_orders) + 1
        order_record = {"order_id": order_id, "items": customer.cart.copy(), "total": total_cost}
        customer.past_orders.append(order_record)
        customer.cart.clear()
        
        print(f"Order ID: {order_id}")
        print("Items:")
        for idx, it in enumerate(order_record["items"], start=1):
            p, q = it["product"], it["quantity"]
            print(f"  {idx}. {p.name} x {q}  @ {p.price}")
        print(f"Total: {order_record['total']}")

    def orderTracking(self, customer, order_id):
        for order in customer.past_orders:
            if order["order_id"] == order_id:
                print(f"Order ID: {order_id}")
                print("Items:")
                for idx, it in enumerate(order["items"], start=1):
                    p, q = it["product"], it["quantity"]
                    print(f"  {idx}. {p.name} x {q}  @ {p.price}")
                print(f"Total: {order['total']}")
                return
        print("Order Not Found")


class Product:
    def __init__(self, name, description, price, online_shop: OnlineShop):
        self.name = name
        self.description = description
        self.price = float(price)
        self.online_shop = online_shop
        online_shop.products.append(self)   


class Customer:
    def __init__(self, name, email, address=""):
        self.name = name
        self.email = email
        self.address = address             
        self.cart = []                     
        self.past_orders = []
  

shop = OnlineShop("BirdZaam's Shop", "www.BirdZaamShop.com")

c1 = Customer("Shiwwai", "J3k@gmail.com", address="Bangkok")
p1 = Product("Duck Down Pillow", "100% White Duck Down", 5990.0, shop)
p2 = Product("Cooling Bolster", "N-Cool from Nitori", 1290.0, shop)

shop.addingItemsToCart(c1, p1, 2)
shop.addingItemsToCart(c1, p2, 1)
shop.checkOut(c1)