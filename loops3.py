#explanation of for loop by adding discount prices in another list
prices=[1000, 1500, 2000, 2500, 3000]
discount_prices=[]
for price in prices:
    discount_price=price*0.8
    discount_price=int(discount_price)
    discount_prices.append(discount_price)
print("Prices of the products before discount are:")
print(prices)
print("Prices of the products after discount are:")
print(discount_prices)
# sum of all the discount prices
total_discount_price=0
for price in discount_prices:
    total_discount_price+=price
print(f"Total discount price is: {total_discount_price}")