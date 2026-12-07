#explanation of for loop using range and len functions and adding 100 to each element of the list
prices=[1000, 1500, 2000, 2500, 3000]
print("Prices of the products before are:")
print(prices)
numbers =range(len(prices))
for num in numbers:
    prices[num]=prices[num]+100
print("Prices of the products after are:")
print(prices)

#explanation of for loop using range and len functions and applying 0.8 discount
prices=[1000, 1500, 2000, 2500, 3000]
print("Prices of the products before discount are:")
print(prices)
numbers =range(len(prices))
for num in numbers:
    prices[num]=prices[num]*0.8
print("Prices of the products after discount are:")
print(prices)