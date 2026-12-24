# Task1

pin = 1234
attempts = 3

while attempts > 0:
    user_pin = int(input("Enter a 4-digit PIN code: "))
    if pin == user_pin:
        print("Access granted!")
        break
    else:
        attempts -= 1
        print(f"Incorrect Pin. Remaining attempts: {attempts}")
    if attempts == 0:
        print("Card Blocked!")
        break

# Task2

user_num = int(input("Enter any positive number: "))
total = 0

for num in range(1, user_num + 1):
    if num % 2 == 0:
        total += num

print(f"The sum of even numbers from 1 to {user_num} is: {total}")


# Task3

user_txt = input("Enter your text: ")
user_txt_without_num = ""

for i in user_txt:
    if i.isdigit():
        continue
    else:
        user_txt_without_num += i

print(user_txt_without_num)
