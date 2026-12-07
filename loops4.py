#Comparison of prices
prices=[200,300,400,500,600,150]
for price in prices:
    if price>=500:
        print(f"Price: {price} is greater than or equal to 500")
    else:
        print(f"Price: {price} is less than 500")

#Find mobile brand from the list
mobile_brands=["Apple", "Samsung", "Google", "Microsoft", "Huawei", "Xiaomi"]
for brand in mobile_brands:
    if brand=="Apple":
        print(f"Brand: {brand} is found in the list")
    else:
        print(f"Brand: {brand} is not found in the list")

#Finding matching text from the mobile brand list
mobile_list=["Apple", "Samsung", "Google", "Microsoft", "Huawei", "Xiaomi", "iphone13", "iphone14", "iphone15"]
for mobile in mobile_list:
    if "iphone" in mobile:
        print(f"Mobile: {mobile} is found in the list")
    else:
        print(f"Mobile: {mobile} is not found in the list")