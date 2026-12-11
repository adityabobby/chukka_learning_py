#providing the default values as parameters to the fucntion
def login(username="admin", password="admin123"):
    print(f"Username: {username}")
    print(f"Password: {password}")

login()

#providing the values as arguments while passing along with varaiables
def login(username, password,source="Website"):
    print(f"Username: {username}")
    print(f"Password: {password}")
    print(f"Source: {source}")

login(password="admin123", username="admin",source="Mobile App")

#assignment to create add to cart function which includes userid , product id , quantity, price an dsource as parameters and print the details of the cart
def add_to_cart(user_id, product_id, quantity, price, source="Website"):
    total_price = quantity * price
    print(f"User ID: {user_id}")
    print(f"Product ID: {product_id}")
    print(f"Quantity: {quantity}")
    print(f"Price per item: {price}")
    print(f"Total Price: {total_price}")
    print(f"Source: {source}")

add_to_cart(user_id=101, product_id=202, quantity=3, price=50)