#creating a function to add two numbers
def add(num1,num2):
    return num1+num2

print(add(10,20))
print(add(100,200))

#creating a function to print the message
def print_message(var1,var2):
    print(f"Hello, {var1} {var2}! This is a sample function to print the message")

print_message("Aditya", "Chukka")
print_message(1234, "Test data")

#creating function to print the full name by taking first and last name as input
def generate_full_name(first_name,last_name):
    return f"{first_name} {last_name}"

full_name=generate_full_name("Aditya","Chukka")
print(full_name)

# basic explanation of creating functions in python for login , sign up and reset password functionality
def login():
    print("This is a sample login function")

def sign_up():
    print("This is a sample sign up function")

def reset_password():
    print("This is a sample reset password function")

login()
sign_up()
reset_password()

#creating login function using email and password
def login(email,password,source):
    if email=="adityachukka89@gmail.com" and password=="Aditya@123":
        print(f"Login successful from {source}")
    else:
        print("Login failed. Please check your email and password.")

login("adityachukka89@gmail.com", "Aditya@123", "Website")
login("wrongemail@gmail.com", "wrongpassword", "Mobile App")