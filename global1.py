#to access global variable inside function we use global keyword
total=0

def add(a,b):
    global total
    total=a+b
    print("addition is:",total)
add(10,20)
print(total)