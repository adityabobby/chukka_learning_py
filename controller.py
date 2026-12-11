from authentication import Authentication

action ="login"

auth=Authentication()

if action=="login":
    auth.login("aditya","Aditya@123")
elif action=="sign_up":
    auth.sign_up("aditya","Aditya@123","aditya@example.com")
elif action=="reset_password":
    auth.reset_password("aditya@example.com")