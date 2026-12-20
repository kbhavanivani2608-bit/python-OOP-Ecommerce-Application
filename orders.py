class orders:

    def __init__(self, orderid, customerid, amount, date):
        self.orderid = orderid
        self.customerid = customerid
        self.amount = amount
        self.date = date

    def __str__(self):
        return f"""
Order Details:
Order ID: {self.orderid}
Customer ID: {self.customerid}
Amount: Rs.{self.amount}
Date: {self.date}
"""