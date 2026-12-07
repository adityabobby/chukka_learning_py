#Explanation of function using the auth sample functions

def create_account():
    email="aditya_chukka@gmail.com"
    password:"12345678"
    print(f"new account is getting created with email:{email}")

def login():
    email="aditya_chukka@gmail.com"
    password="12345678"
    print(f"login status: {email=='aditya_chukka@gmail.com' and password=='12345678'}")

def reset_password():
    email="aditya_chukka@gmail.com"
    if email=="aditya_chukka@gmail.com":
        print("email sent to reset the password")
    else:
        print("email not found")

create_account()
login()
reset_password()
