product_data={"id":1,"name":"Laptop","price":1000,"quantity":5,"images":["image1.jpg","image2.jpg","image3.jpg"],"specifications":{"processor":"Intel i7","ram":"16GB","storage":"512GB SSD"}}

print(product_data["name"])
product_data["price"]=1200
print(product_data["price"])

product_data["videos"]=["video1.mp4","video2.mp4"]
print(product_data["videos"])
print(product_data)

# use of keys from the product_data dictionary
product_keys=product_data.keys()
print(product_keys)

product_values=product_data.values()
print(product_values)

for key in product_keys:
    print(f"Key: {key}, Value: {product_data[key]}")
    if key=="videos":
        print(f"Videos: {product_data[key]}")

for key, value in product_data.items():
    print(f"Key: {key}, Value: {value}")

# use of get method to access the values from the dictionary
print(product_data.get("name"))

# use of dictionary present inside another dictionary

user_data={"id":1,"name":"John Doe","email":"john.doe@example.com","address":{"street":"123 Main St","city":"New York","state":"NY","zip":"10001"}}
print(user_data["address"]["city"])