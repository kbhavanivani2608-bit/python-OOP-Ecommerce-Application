
class product:
    def __init__(self, productId, productName, price, brand):
        self.productId = productId
        self.productName = productName
        self.price = price
        self.brand = brand

    def get_productDetails(self):
        return f"Product ID: {self.productId}, Name: {self.productName}, Price: {self.price}, Brand: {self.brand}"

    def __str__(self):
        return f"{self.productId} - {self.productName} - Rs.{self.price} - {self.brand}"