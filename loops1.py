#explanation of for loop using range and len functions
titles=["iphone","samsung","nokia","oppo","vivo"]
numbers=range(len(titles))
for num in numbers:
    print(f"Index: {num} and Title: {titles[num]}")

for title in titles:
    print(f"Title: {title}")