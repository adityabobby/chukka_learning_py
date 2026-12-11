class Authentication:
    def login(self, username, password):
        print(f"username and password details are {username} and {password}")

    def sign_up(self, username, password, email):
        print(f"username, password and email details are {username}, {password} and {email}")

    def reset_password(self, email):
        print(f"reset password link has been sent to {email}")



auth = Authentication()
auth.login("aditya", "Aditya@123")
auth.sign_up("aditya", "Aditya@123", "aditya@example.com")
auth.reset_password("aditya@example.com")