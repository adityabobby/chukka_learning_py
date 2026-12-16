#basic explanation of exception and how it looks
prices=[100,200,300,400,500]
try:
    print(prices[0])
    print(prices[1])
    print(prices[2])
    print(prices[3])
    print(prices[4])
    print(prices[5])
except:
    print("index out of range error")
print("program continues after exception handling")

#syntax of try and except block using exception as e for iNdex out of range error
try:
    print(prices[0])
    print(prices[1])
    print(prices[2])
    print(prices[3])
    print(prices[4])
    print(prices[5])
except Exception as e:
    print(e)
    print(type(e))
print("program continues after exception handling")

#another example of try and except block using exception as e for name error
try:
    print(name)
except Exception as e:
    print(e)
    print(type(e))
print("program continues after exception handling")

#handling both exceptions index out of range and name error in a single try and except block
try:
    print(prices[0])
    print(prices[1])
    print(prices[2])
    print(prices[3])
    print(prices[4])
  #  print(prices[5])
  #  print(name)
    print(10/0)
except IndexError as e:
    print(e)
    print("Index not present")
except NameError as e:
    print(e)
    print("Name not defined")
except Exception as e:
    print(e)
    print("An unexpected error occurred")
print("program continues after exception handling")

#basic example of going to else if no exception occured
try:
    print(prices[0])
except Exception as e:
    print(e)
else:
    print("No exception occurred")

#basic example of going to finally block if exception occured or not
try:
    print(prices[0])
except Exception as e:
    print(e)
finally:
    print("This block will always execute regardless of exception")
