brands=["Nike", "Adidas", "Puma", "Reebok", "Under Armour"]
isFound=False
index=0
while isFound==False:
    if brands[index]=='Under Armour':
        isFound=True
    index=index+1
    if index==len(brands):
        break
print(isFound)

