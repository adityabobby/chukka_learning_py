from payments import Payments

class RazorPay(Payments):
    def __init__(self, amount, userid,productid):
        super().__init__(amount, userid)
        self.productid = productid

    def test_method(self):
        print(f"Testing RazorPay ")

rzpay = RazorPay(100, 1, 101)

rzpay.get_success_message()
rzpay.get_failure_message()
rzpay.test_method()
rzpay.create_order()
rzpay.orderid = 20
rzpay.create_order()

