from product import product
from customer import customer
from payment import creditcardpayment, upipayment
from orders import orders
import random
from datetime import datetime

def getproducts():
    product1 = product(6789, "AC", 7000, "Haier")
    product2 = product(3425, "AC", 6000, "LG")
    product3 = product(1245, "Fridge", 8000, "Samsung")
    product4 = product(9876, "Laptop", 45000, "Dell")
    product5 = product(4567, "Mobile", 25000, "OnePlus")

    return [product1, product2, product3, product4, product5]

print("WELCOME TO E-COMMERCE APPLICATION")

option1 = input("1. Register  2. Login: ")

if option1 == "1" or option1 == "2":

    name = input("Enter your name: ")
    phone = input("Enter your phone number: ")
    address = input("Enter your address: ")
    email = input("Enter your email: ")
    city = input("Enter your city: ")

    id = random.randint(1000, 9999)

    customer1 = customer(id, name, phone, city, email)

    print(customer1)

    products = getproducts()
    order_list = []

    while True:

        print("\n1. Shop")
        print("2. Cart")
        print("3. Make Payment")
        print("4. Order Details")
        print("5. Exit")

        option2 = input("Select your option: ")

        if option2 == "1":

            print("\nAvailable Products:")

            for item in products:
                print(item)

            choice = input("Enter product ID to add to cart: ")

            found = False

            for item in products:
                if str(item.productId) == choice:
                    customer1.addproduct(item)
                    found = True
                    break

            if not found:
                print("Invalid Product ID!")

        elif option2 == "2":

            customer1.getcart()
            print("Total Bill: Rs.", customer1.get_total_bill())

            remove = input("Do you want to remove product? (yes/no): ")

            if remove.lower() == "yes":
                pid = int(input("Enter product ID: "))
                customer1.removeproduct(pid)

        elif option2 == "3":

            bill = customer1.get_total_bill()

            if bill == 0:
                print("Your cart is empty!")
                continue

            print("Total Bill: Rs.", bill)
            print("1. Credit Card")
            print("2. UPI")

            choice = input("Select payment method: ")

            if choice == "1":
                card = input("Enter your card number: ")
                payment1 = creditcardpayment("Credit Card", card)

            elif choice == "2":
                upi = input("Enter your UPI ID: ")
                payment1 = upipayment("UPI", upi)

            else:
                print("Invalid payment option!")
                continue

            print(payment1.makepayment(bill))

            order_id = random.randint(10000, 99999)

            order1 = orders(
                order_id,
                customer1.Id,
                bill,
                datetime.now().strftime("%d-%m-%Y %H:%M")
            )

            order_list.append(order1)
            customer1.carts.clear()

            print("Order placed successfully!")

        elif option2 == "4":

            if not order_list:
                print("No orders found!")
            else:
                for order in order_list:
                    print(order)

        elif option2 == "5":

            print("Thank you for shopping!")
            break

        else:
            print("Invalid option!")

else:
    print("Invalid registration/login option!")