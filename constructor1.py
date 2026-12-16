class Authentication2:
    def __init__(self,username,password):
        self.username=username
        self.password=password

#auth1=Authentication2("aditya","Aditya@123")
#print(auth1.username)
#print(auth1.password)
    def get_username(self):
        return self.username

    def get_password(self):
        return self.password

    def set_username(self,username):
        self.username=username

    def set_password(self,password):
        self.password=password

auth1=Authentication2("aditya","Aditya@123")
print(auth1.get_username())
print(auth1.get_password())
auth1.set_username("aditya_chukka")
auth1.set_password("Aditya@1234")
print(auth1.get_username())
print(auth1.get_password())