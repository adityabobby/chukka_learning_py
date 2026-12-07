#True and False
is_subscribed=False
is_liked=True
num_one=20
num_two=20
print(num_one==num_two)

#another example of True and False
num_one=20
num_two=30
print(num_one>num_two)

#another example of strings
user_name="abc1234"
password="abc12345"
print(user_name==password)
password="abc1234"
print(user_name==password)

#list data
student_names=["Aditya", "Chukka", "Bobby"]
print(student_names)
student_names[0]="Aditya1   ".strip()
student_names[1]="Chukka".lower()
student_names[2]="Bobby".upper()
print(student_names)
 
#another example of list data
product_info=["Iphone",5000,True]
product_prices=[5000,2000,1000]
product_availability=[True, False, True, False]
print(product_info)
print(product_prices)
print(product_availability)