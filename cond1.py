#Admin --->Welcome to dashboard
#Student --->Please find your courses
#Tutor --->Please find messages from students
#    --->you are not allowed to access this page
user_role="Admin"
if user_role=="Admin":
    print("Welcome to dashboard")
elif user_role=="Student":
    print("Please find your courses")
elif user_role=="Tutor":
    print("Please find messages from students")
else:
    print("You are not allowed to access this page")


#Apply if else for numbers

total_cart_value=400
cutoff_value=500
if total_cart_value>=cutoff_value:
    print("You are eligible for free shipping")
else:
    diff=cutoff_value-total_cart_value
    print(f"You are not eligible for free shipping, please add {diff} more to your cart to get free shipping")


#Student marks and grade calculation
marks=10
if marks>=80:
    print("Grade: A")
elif marks>=60:
    print("Grade: B")
else:
    print("Grade: C")