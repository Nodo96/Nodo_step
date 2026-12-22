# Task1

user_age = int(input("Enter your age: "))
if user_age >= 65:
    print(f"Your ticket price is 10$")
elif user_age >= 13:
    print(f"Your ticket price is 15$")
elif user_age >= 5:
    print(f"Your ticket price is 8$")
elif user_age > 0:
    print(f"Your ticket price is 0$")
else:
    print(f"Invalid age entered.")

# Task2

cart_total = float(input("Enter your cart Total: "))
user_promo_code = input("Enter promo code: ")
is_vip = True
is_guest = False
promo_code = "SAVE10"

if cart_total >= 50 or is_vip:
    print("You got a Free Shipping.")
else:
    print("You pay for Shipping.")

if not is_guest and user_promo_code == promo_code:
    cart_total -= cart_total * 0.1
    print(f"10% discount was applied, Your final total price is {cart_total}")
else:
    print("Promo code was not applied.")

# Task3

pin = 1996
balance = 1500

user_pin = int(input("Enter your PIN: "))

if user_pin == pin:
    print("Correct PIN.")
    requested_amount = int(input("Enter amount: "))
    if requested_amount <= balance:
        balance -= requested_amount
        print(f"Withdraw successful! Remaining balance: {balance}")
    else:
        print("Amount of your balance is not enough.")
else:
    print("Incorrect PIN. Access Denied.")



