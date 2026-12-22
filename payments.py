class Payments:
    def __init__(self,amount,userid):
        self.amount = amount
        self.userid = userid
        self.orderid = 10

    def create_order(self):
        print(f"Creating order for user {self.userid} with amount {self.amount}which will be assigned order id {self.orderid}")
       
    def get_failure_message(self):
        print(f"Payment failed for user {self.userid} with amount {self.amount} and order id {self.orderid}")

    def get_success_message(self):
        print(f"Payment successful for user {self.userid} with amount {self.amount} and order id {self.orderid}")