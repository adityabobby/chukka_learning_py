#Finding the mobile brand from the list using boolean variable
mobile_brands=["Apple", "Samsung", "Google", "Microsoft", "Huawei", "Xiaomi"]
brand_found=False
search_branch="Apple"
for brand in mobile_brands:
    if brand==search_branch:
        brand_found=True
        break   
if brand_found:
    print(f"Brand: {search_branch} is found in the list")
else:
    print(f"Brand: {search_branch} is not found in the list")