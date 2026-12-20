
class customer:
    def __init__(self, Id, name, phone_no, city, email):
        self.Id = Id
        self.name = name
        self.phone_no = phone_no
        self.city = city
        self.email = email
        self.carts = []

    def __str__(self):
        return f"""
Customer Details:
ID: {self.Id}
Name: {self.name}
Phone: {self.phone_no}
City: {self.city}
Email: {self.email}
"""

    def addproduct(self, product):
        self.carts.append(product)
        print("Product added successfully!")

    def removeproduct(self, productId):
        for item in self.carts:
            if item.productId == productId:
                self.carts.remove(item)
                print("Product removed successfully!")
                return
        print("Product not found in cart!")

    def getcart(self):
        if not self.carts:
            print("Your cart is empty!")
            return

        print("\nYour Shopping Cart:")
        for item in self.carts:
            print(item)

    def get_total_bill(self):
        total_bill = 0
        for item in self.carts:
            total_bill += item.price
        return total_bill