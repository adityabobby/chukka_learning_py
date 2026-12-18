from authentication1 import Authentication1

auth1 = Authentication1()

actions="reset_password"

if actions == "login":
    auth1.login("john_doe", "secret_password")
elif actions == "signup":
    auth1.signup("jane_doe", "another_password")
elif actions == "reset_password":
    auth1.reset_password("john_doe")