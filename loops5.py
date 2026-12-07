#storing the filtered prices somwhere and then printing the length of the filtered prices
prices=[200,300,400,500,600,150]
filtered_prices=[]
for price in prices:
    if price>=500:
        filtered_prices.append(price)
print(f"Filtered prices: {filtered_prices}")
no_of_filtered_prices=len(filtered_prices)
print(f"Length of filtered prices: {no_of_filtered_prices}")
if  no_of_filtered_prices==0:
    print(f"0 filtered prices found")
else:
    print(f"{no_of_filtered_prices} filtered prices found")