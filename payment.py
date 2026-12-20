
from abc import ABC, abstractmethod

class payment(ABC):

    def __init__(self, payment_type):
        self.payment_type = payment_type

    @abstractmethod
    def makepayment(self, amt):
        pass

class creditcardpayment(payment):

    def __init__(self, payment_type, cardno):
        super().__init__(payment_type)
        self.cardno = cardno

    def makepayment(self, amt):
        return f"Credit Card Payment Successful!\nType: {self.payment_type}\nCard: {self.cardno}\nAmount: Rs.{amt}"

class upipayment(payment):

    def __init__(self, payment_type, upi_id):
        super().__init__(payment_type)
        self.upi_id = upi_id

    def makepayment(self, amt):
        return f"UPI Payment Successful!\nType: {self.payment_type}\nUPI ID: {self.upi_id}\nAmount: Rs.{amt}"