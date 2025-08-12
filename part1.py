product_list = []

def add_product(product_list):

    name = input("Enter Product Name: ").strip()
    quantity = int(input("Enter Quantity: ").strip())

    product = {"name": name, "quantity": quantity}
    product_list.append(product)

def show_products(product_list):
   
    print("Product List:")
    for i, item in enumerate(product_list, start=1):
        print(f"{i}. {item['name']} - {item['quantity']} units")

add_product(product_list)
add_product(product_list)
show_products(product_list)